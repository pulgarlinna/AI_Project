"""
Sistema inicial de recomendación de productos basado en contenido.

El CSV debe incluir las columnas `product_id`, `name`, `category`,
`description` y `price`. Ajusta las constantes de configuración si tu archivo
usa otros nombres de columnas.
"""

from pathlib import Path

import pandas as pd
from scipy.sparse import csr_matrix, hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler


# ---------------------------------------------------------------------------
# Configuración
# ---------------------------------------------------------------------------

DATA_FILE = Path(__file__).with_name("product_data.csv")
PRODUCT_ID_COLUMN = "product_id"
PRODUCT_NAME_COLUMN = "name"

# Elige aquí las características que describen tus productos.
# Las columnas de texto se procesan con TF-IDF y las numéricas se escalan.
FEATURE_COLUMNS = ["category", "description", "price"]

# Si se deja en None, se usa el primer producto del CSV como ejemplo.
PRODUCT_ID_TO_RECOMMEND = None
NUMBER_OF_RECOMMENDATIONS = 5


# ---------------------------------------------------------------------------
# Carga y validación de datos
# ---------------------------------------------------------------------------

def load_product_data(file_path: Path = DATA_FILE) -> pd.DataFrame:
    """Carga el CSV y comprueba que contenga las columnas identificadoras."""
    products = pd.read_csv(file_path)

    required_columns = [PRODUCT_ID_COLUMN, PRODUCT_NAME_COLUMN]
    missing_columns = [
        column for column in required_columns if column not in products.columns
    ]
    if missing_columns:
        raise ValueError(
            "Faltan columnas obligatorias en el CSV: "
            + ", ".join(missing_columns)
        )

    if products.empty:
        raise ValueError("El archivo CSV no contiene productos.")
    if products[PRODUCT_ID_COLUMN].isna().any():
        raise ValueError(f"La columna '{PRODUCT_ID_COLUMN}' contiene valores vacíos.")
    if products[PRODUCT_ID_COLUMN].duplicated().any():
        raise ValueError(f"La columna '{PRODUCT_ID_COLUMN}' debe tener valores únicos.")

    # Los índices consecutivos permiten relacionar filas con las matrices del modelo.
    return products.reset_index(drop=True)


# ---------------------------------------------------------------------------
# Selección y preparación de características
# ---------------------------------------------------------------------------

def select_product_features(products: pd.DataFrame) -> pd.DataFrame:
    """Selecciona y valida las características configuradas para el modelo."""
    missing_columns = [
        column for column in FEATURE_COLUMNS if column not in products.columns
    ]
    if missing_columns:
        raise ValueError(
            "No se encontraron estas características en el CSV: "
            + ", ".join(missing_columns)
            + ". Actualiza FEATURE_COLUMNS para que coincida con tus datos."
        )

    if not FEATURE_COLUMNS:
        raise ValueError("FEATURE_COLUMNS debe incluir al menos una característica.")

    return products.loc[:, FEATURE_COLUMNS].copy()


# ---------------------------------------------------------------------------
# Entrenamiento del modelo de recomendación
# ---------------------------------------------------------------------------

def train_recommender(
    products: pd.DataFrame,
) -> tuple[NearestNeighbors, object]:
    """Entrena un buscador de productos similares a partir de sus características."""
    features = select_product_features(products)
    text_columns = features.select_dtypes(
        include=["object", "string", "category"]
    ).columns
    numeric_columns = features.select_dtypes(include="number").columns

    feature_blocks = []

    # Une las columnas descriptivas y calcula sus vectores TF-IDF.
    if len(text_columns) > 0:
        text_data = (
            features.loc[:, text_columns]
            .fillna("")
            .astype(str)
            .agg(" ".join, axis=1)
        )
        text_vectors = TfidfVectorizer().fit_transform(text_data)
        feature_blocks.append(text_vectors)

    # Imputa valores numéricos ausentes y normaliza sus escalas.
    if len(numeric_columns) > 0:
        numeric_data = features.loc[:, numeric_columns].copy()
        numeric_data = numeric_data.fillna(numeric_data.median()).fillna(0)
        numeric_vectors = StandardScaler().fit_transform(numeric_data)
        feature_blocks.append(csr_matrix(numeric_vectors))

    if not feature_blocks:
        raise ValueError("No se pudieron generar características para entrenar.")

    # Combina los vectores y entrena vecinos con distancia coseno.
    product_vectors = (
        feature_blocks[0]
        if len(feature_blocks) == 1
        else hstack(feature_blocks, format="csr")
    )
    model = NearestNeighbors(metric="cosine", algorithm="brute")
    model.fit(product_vectors)
    return model, product_vectors


# ---------------------------------------------------------------------------
# Generación de recomendaciones
# ---------------------------------------------------------------------------

def recommend_products(
    product_id: object,
    products: pd.DataFrame,
    model: NearestNeighbors,
    product_vectors: object,
    number_of_recommendations: int = NUMBER_OF_RECOMMENDATIONS,
) -> pd.DataFrame:
    """Devuelve los productos más similares al producto indicado."""
    if number_of_recommendations < 1:
        raise ValueError("number_of_recommendations debe ser al menos 1.")

    matching_rows = products.index[products[PRODUCT_ID_COLUMN] == product_id]
    if len(matching_rows) == 0:
        raise ValueError(f"No existe un producto con ID {product_id!r}.")

    product_index = int(matching_rows[0])
    neighbor_count = min(number_of_recommendations + 1, len(products))
    distances, indices = model.kneighbors(
        product_vectors[product_index], n_neighbors=neighbor_count
    )

    # Se excluye el producto consultado y se conserva el orden por similitud.
    recommendations = [
        index for index in indices[0] if index != product_index
    ][:number_of_recommendations]

    result = products.iloc[recommendations].copy()
    result["similarity"] = [
        1 - distance
        for index, distance in zip(indices[0], distances[0])
        if index != product_index
    ][:number_of_recommendations]
    return result


# ---------------------------------------------------------------------------
# Ejecución de ejemplo
# ---------------------------------------------------------------------------

def main() -> None:
    """Carga los datos, entrena el modelo y muestra recomendaciones."""
    products = load_product_data()
    model, product_vectors = train_recommender(products)

    product_id = (
        PRODUCT_ID_TO_RECOMMEND
        if PRODUCT_ID_TO_RECOMMEND is not None
        else products.iloc[0][PRODUCT_ID_COLUMN]
    )
    recommendations = recommend_products(
        product_id,
        products,
        model,
        product_vectors,
        number_of_recommendations=NUMBER_OF_RECOMMENDATIONS,
    )

    selected_product = products.loc[
        products[PRODUCT_ID_COLUMN] == product_id, PRODUCT_NAME_COLUMN
    ].iloc[0]
    print(f"Productos recomendados para '{selected_product}':")
    if recommendations.empty:
        print("No hay otros productos disponibles para recomendar.")
    else:
        columns_to_show = [
            PRODUCT_ID_COLUMN,
            PRODUCT_NAME_COLUMN,
            "similarity",
        ]
        print(recommendations.loc[:, columns_to_show].to_string(index=False))


if __name__ == "__main__":
    main()
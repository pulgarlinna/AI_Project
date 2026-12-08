# AI_Project - Sistema de recomendación de productos

## 1. Datos de la estudiante

- Estudiante: Linna Pulgar
- Carrera: Gestión Turística
- Institución: INACAP
- Actividad formativa: GitHub Copilot

## 2. Introducción

El presente proyecto tiene como finalidad explorar el uso de herramientas de inteligencia artificial aplicadas al desarrollo de software, utilizando GitHub Copilot como asistente para la generación de código en Python.

Para esta actividad se desarrolló un sistema de recomendación de productos basado en contenido, capaz de analizar las características de diferentes productos y generar recomendaciones según su similitud.

## 3. Objetivo general

Desarrollar un sistema de recomendación de productos utilizando inteligencia artificial y aprendizaje automático, con el apoyo de GitHub Copilot y Visual Studio Code.

## 4. Objetivos específicos

- Explorar las funcionalidades de GitHub Copilot.
- Crear y administrar un repositorio en GitHub.
- Utilizar Visual Studio Code como entorno de desarrollo.
- Generar código en Python mediante inteligencia artificial.
- Implementar un modelo de recomendación de productos.
- Comprobar el funcionamiento del sistema mediante datos de ejemplo.
- Documentar el proceso de desarrollo y los resultados obtenidos.

## 5. Herramientas y tecnologías utilizadas

| Herramienta | Función |
|---|---|
| GitHub | Almacenamiento y administración del repositorio. |
| Git | Control de versiones del proyecto. |
| GitHub Copilot | Asistente de inteligencia artificial para generar código. |
| Visual Studio Code | Entorno de desarrollo. |
| Python 3.15.2 | Lenguaje de programación. |
| uv | Administración de Python y sus bibliotecas. |
| pandas | Carga y procesamiento de datos. |
| scipy | Operaciones matemáticas. |
| scikit-learn | Implementación del modelo de aprendizaje automático. |
| NumPy | Procesamiento de datos numéricos. |
| CSV | Almacenamiento de los datos de productos. |

## 6. Procedimiento de desarrollo

### 6.1. Creación del repositorio

Se creó un repositorio en GitHub denominado AI_Project, incorporando un archivo README.md para documentar el desarrollo del proyecto.

### 6.2. Instalación y configuración de Git

Se instaló Git en Windows para permitir la comunicación entre el computador y el repositorio de GitHub.

Se verificó su funcionamiento mediante el comando:

    git --version

La versión obtenida fue 2.56.1.windows.2.

### 6.3. Clonación del repositorio

Se utilizó la terminal de Visual Studio Code para clonar el repositorio mediante el comando:

    git clone https://github.com/pulgarlinna/AI_Project.git

Posteriormente, se abrió la carpeta AI_Project en Visual Studio Code.

### 6.4. Creación del archivo Python

Se creó el archivo recommendation_system.py, destinado a contener el código del sistema de recomendación de productos.

### 6.5. Instalación de Python

Se instaló la extensión de Python de Microsoft en Visual Studio Code y posteriormente Python mediante la herramienta uv.

Se verificó la instalación obteniendo la versión Python 3.15.2.

### 6.6. Generación del código con GitHub Copilot

Se utilizó el chat de GitHub Copilot para solicitar la generación de un sistema de recomendación de productos.

La instrucción solicitó utilizar inteligencia artificial, aprendizaje automático, bibliotecas de Python, carga de datos desde un archivo CSV y comentarios explicativos en español.

GitHub Copilot generó un programa de aproximadamente 211 líneas de código, organizado en diferentes secciones.

El código generado fue aceptado y guardado en el archivo recommendation_system.py.

### 6.7. Creación del entorno virtual

Para administrar las bibliotecas necesarias sin afectar otras instalaciones del computador, se creó un entorno virtual mediante el comando:

    uv venv --python 3.15

El entorno virtual se almacenó en la carpeta .venv.

### 6.8. Instalación de bibliotecas

Se instalaron las bibliotecas necesarias mediante el comando:

    uv pip install --python .venv\Scripts\python.exe pandas scipy scikit-learn

Las bibliotecas principales instaladas fueron:

- pandas 3.1.2
- scipy 1.18.1
- scikit-learn 1.9.1
- numpy 2.5.5

Después de la instalación desaparecieron las advertencias relacionadas con las importaciones de las bibliotecas.

### 6.9. Creación del archivo de datos

Se creó el archivo product_data.csv, incorporando 15 productos ficticios pertenecientes a tres categorías:

- Bebidas.
- Tecnología.
- Deportes.

Los datos fueron elaborados con fines educativos y de prueba.

El archivo contiene las siguientes columnas:

| Columna | Descripción |
|---|---|
| product_id | Identificador único del producto. |
| name | Nombre del producto. |
| category | Categoría del producto. |
| description | Características del producto. |
| price | Precio ficticio en pesos chilenos. |

## 7. Funcionamiento del sistema

El sistema utiliza un modelo de recomendación basado en contenido.

Su funcionamiento consiste en:

1. Cargar los datos desde el archivo product_data.csv.
2. Procesar las características textuales y numéricas de los productos.
3. Transformar la información textual mediante TF-IDF.
4. Estandarizar las características numéricas.
5. Combinar las características de los productos.
6. Entrenar un modelo de vecinos más cercanos (NearestNeighbors).
7. Identificar productos similares.
8. Mostrar recomendaciones ordenadas según su puntuación de similitud.

## 8. Ejecución del programa

Para ejecutar el sistema se utilizó el siguiente comando en la terminal de Visual Studio Code:

    .\.venv\Scripts\python.exe recommendation_system.py

El programa se ejecutó correctamente y generó cinco recomendaciones para el producto Café molido.

## 9. Resultados obtenidos

| Producto recomendado | Puntuación de similitud | Similitud porcentual |
|---|---:|---:|
| Café en grano | 0.846096 | 84.61% |
| Té negro | 0.661881 | 66.19% |
| Té verde | 0.592743 | 59.27% |
| Chocolate caliente | 0.585314 | 58.53% |
| Botella térmica | 0.393813 | 39.38% |

El producto con mayor similitud fue Café en grano, lo cual resulta coherente debido a las características y categorías compartidas con el producto Café molido.

Las puntuaciones representan similitud entre productos y no probabilidades de compra ni porcentajes de precisión del modelo.

La prueba realizada permitió comprobar el funcionamiento inicial del sistema con los datos de ejemplo.

## 10. Dificultades y soluciones

Durante el desarrollo se presentaron diferentes dificultades técnicas:

### Git no reconocido en la terminal

Se solucionó instalando Git y verificando su disponibilidad mediante el comando git --version.

### Comando code no reconocido

Se abrió manualmente la carpeta del repositorio desde Visual Studio Code.

### Python no reconocido inicialmente

Se configuró temporalmente la variable PATH de la terminal y se verificó la instalación mediante python3.15 --version.

### Bibliotecas no instaladas

Se identificó que faltaban pandas, scipy y scikit-learn.

### Ausencia de un entorno virtual

Se creó un entorno virtual mediante uv y se instalaron las bibliotecas dentro de este.

### Validación automática de Copilot

Se omitieron las solicitudes de ejecución automática de pruebas para realizar posteriormente la comprobación manual del programa.

Finalmente, se logró ejecutar el sistema sin errores durante la prueba realizada.

## 11. Estructura del proyecto

- README.md: documentación del proyecto.
- recommendation_system.py: código del sistema de recomendación.
- product_data.csv: datos ficticios de los productos.
- .venv: entorno virtual local de Python.

## 12. Evidencias del desarrollo

En este apartado se incorporarán las capturas de pantalla correspondientes a:

- Creación del repositorio en GitHub.
- Instalación y verificación de Git.
- Clonación del repositorio.
- Creación del archivo Python.
- Instalación y configuración de Python.
- Instrucción enviada a GitHub Copilot.
- Generación del código mediante inteligencia artificial.
- Creación del entorno virtual.
- Instalación de las bibliotecas.
- Creación del archivo CSV.
- Ejecución del sistema y resultados obtenidos.

## 13. Conclusión

El desarrollo de esta actividad permitió conocer y aplicar herramientas de inteligencia artificial orientadas a la programación, especialmente GitHub Copilot.

Mediante su utilización fue posible generar un sistema de recomendación de productos, comprender la función de diferentes bibliotecas de Python y aplicar conceptos básicos de aprendizaje automático.

Además, la actividad permitió desarrollar habilidades relacionadas con el control de versiones, la administración de repositorios, la resolución de problemas técnicos y la documentación de proyectos.

Los resultados obtenidos demostraron el funcionamiento inicial del sistema de recomendación con los datos de prueba.

GitHub Copilot constituye una herramienta de apoyo al desarrollo de software, cuyo uso requiere revisión humana, validación de resultados y comprensión del código generado.

## 14. Referencias bibliográficas

- GitHub Copilot: https://docs.github.com/en/copilot
- GitHub Docs: https://docs.github.com/
- Python: https://www.python.org/
- Visual Studio Code: https://code.visualstudio.com/
- pandas: https://pandas.pydata.org/
- scikit-learn: https://scikit-learn.org/
- SciPy: https://scipy.org/
- uv: https://docs.astral.sh/uv/

## 15. Repositorio del proyecto

https://github.com/pulgarlinna/AI_Project


---

## 16. Evidencias del desarrollo del proyecto

En este apartado se presentan las evidencias gráficas del proceso de desarrollo del sistema de recomendación de productos mediante Python y GitHub Copilot. Se documentan las etapas de configuración, programación, resolución de problemas técnicos y ejecución del sistema.

### Evidencia 01. Clonación del repositorio

Se realizó la clonación del repositorio AI_Project desde GitHub mediante el comando git clone en la terminal de Visual Studio Code. Esto permitió disponer de una copia local del proyecto para comenzar su desarrollo.

![Clonación del repositorio](evidencias/01_clonacion_repositorio.png)

### Evidencia 02. Apertura del proyecto

Se abrió la carpeta AI_Project en Visual Studio Code, permitiendo acceder a los archivos del repositorio y establecer el espacio de trabajo para desarrollar el sistema.

![Apertura del proyecto](evidencias/02_apertura_proyecto.png)

### Evidencia 03. Creación del archivo Python

Se creó el archivo recommendation_system.py, destinado a contener el código principal del sistema de recomendación de productos desarrollado con asistencia de inteligencia artificial.

![Creación del archivo Python](evidencias/03_creacion_archivo_python.png)

### Evidencia 04. Instalación de la extensión de Python

Se inició la instalación de la extensión oficial de Python de Microsoft en Visual Studio Code, necesaria para facilitar la programación, el reconocimiento del lenguaje y la ejecución del código.

![Extensión de Python](evidencias/04_extension_python.png)

### Evidencia 05. Instalación de Python

Se instaló Python mediante la herramienta uv, preparando el entorno de desarrollo necesario para ejecutar el sistema de recomendación.

![Instalación de Python](evidencias/05_instalacion_python.png)

### Evidencia 06. Identificación de un problema de configuración

Durante la configuración inicial, la terminal no reconoció el comando python. Este problema permitió identificar la necesidad de ajustar la configuración de acceso al intérprete de Python.

![Problema de configuración](evidencias/06_error_configuracion_python.png)

### Evidencia 07. Solicitud de código a GitHub Copilot

Se utilizó GitHub Copilot para solicitar la generación de un sistema de recomendación de productos mediante inteligencia artificial y aprendizaje automático. La solicitud incluyó el uso de bibliotecas especializadas, comentarios explicativos en español y una estructura organizada del código.

![Solicitud a GitHub Copilot](evidencias/07_solicitud_github_copilot.png)

### Evidencia 08. Generación del código mediante inteligencia artificial

GitHub Copilot generó una propuesta de código para el archivo recommendation_system.py, incorporando funciones para procesar datos, seleccionar características y generar recomendaciones de productos.

![Generación del código](evidencias/08_generacion_codigo_copilot.png)

### Evidencia 09. Código generado

Se obtuvo el código del sistema de recomendación basado en contenido. Este utiliza pandas para el procesamiento de datos, SciPy para el manejo de matrices y scikit-learn para la transformación de características y la aplicación del algoritmo de vecinos más cercanos.

![Código generado](evidencias/09_codigo_generado.png)

### Evidencia 10. Identificación de un error de instalación

Durante la instalación de las bibliotecas necesarias, se presentó un error debido a la ausencia de un entorno virtual de Python. Se identificó la causa del problema para continuar con su resolución.

![Error de instalación](evidencias/10_error_instalacion_bibliotecas.png)

### Evidencia 11. Creación del entorno virtual

Para solucionar el problema anterior, se creó un entorno virtual denominado .venv mediante la herramienta uv. Este entorno permite administrar las dependencias del proyecto de manera independiente.

![Creación del entorno virtual](evidencias/11_creacion_entorno_virtual.png)

### Evidencia 12. Instalación exitosa de las bibliotecas

Una vez creado el entorno virtual, se instalaron correctamente las bibliotecas pandas, SciPy y scikit-learn, junto con sus dependencias. Esto permitió disponer de los recursos necesarios para ejecutar el sistema.

![Instalación de bibliotecas](evidencias/12_instalacion_bibliotecas.png)

### Evidencia 13. Creación de la base de datos de productos

Se creó el archivo product_data.csv, compuesto por 15 productos de ejemplo pertenecientes a diferentes categorías. Cada registro contiene un identificador, nombre, categoría, descripción y precio, información utilizada por el sistema para generar recomendaciones.

![Base de datos de productos](evidencias/13_base_datos_productos.png)

### Evidencia 14. Ejecución exitosa del sistema de recomendación

Se ejecutó el archivo recommendation_system.py utilizando el intérprete del entorno virtual. El sistema procesó los datos y generó cinco recomendaciones para el producto Café molido, ordenadas según su puntuación de similitud.

Los resultados obtenidos fueron:

| Producto recomendado | Puntuación de similitud |
|---|---:|
| Café en grano | 0.846096 |
| Té negro | 0.661881 |
| Té verde | 0.592743 |
| Chocolate caliente | 0.585314 |
| Botella térmica | 0.393813 |

La ejecución demuestra que el sistema funciona correctamente para el caso de prueba realizado y que es capaz de identificar productos con características similares.

![Ejecución exitosa del sistema](evidencias/14_ejecucion_exitosa.png)

### Evidencia 15. Documentación del proyecto

Se elaboró el archivo README.md para documentar el objetivo del proyecto, las herramientas utilizadas, el procedimiento de desarrollo, la metodología aplicada, los resultados obtenidos y las referencias bibliográficas.

![Documentación del proyecto](evidencias/15_documentacion_readme.png)

### Evidencia 16. Subida exitosa del proyecto a GitHub

Una vez finalizado el desarrollo, la ejecución y la documentación del sistema de recomendación de productos, se prepararon los archivos mediante el comando `git add` y se registraron los cambios mediante `git commit`.

Posteriormente, se ejecutó el comando `git push origin main` para transferir los archivos desde el repositorio local al repositorio remoto de GitHub.

Durante este proceso fue necesario configurar la identidad del usuario en Git y autorizar el acceso mediante Git Credential Manager.

La terminal confirmó que la transferencia de los archivos se completó exitosamente, sin errores.

![Evidencia 16 - Subida exitosa a GitHub](evidencias/16_subida_exitosa_github.png)

### Evidencia 17. Verificación del repositorio publicado en GitHub

Se accedió al repositorio remoto AI_Project mediante el navegador web para verificar la correcta publicación del proyecto.

Se comprobó la disponibilidad del código fuente en Python, la base de datos de productos, el archivo README.md y la carpeta de evidencias.

Además, se verificó que el repositorio fuera público y que la documentación se visualizara correctamente, facilitando su revisión por parte del docente.

Repositorio del proyecto:

https://github.com/pulgarlinna/AI_Project

![Evidencia 17 - Publicación del repositorio en GitHub](evidencias/17_publicacion_repositorio_github.png)


---

## 17. Reflexión final del proceso

El desarrollo de esta actividad permitió explorar la aplicación de la inteligencia artificial en la programación mediante GitHub Copilot, comprendiendo su utilidad como herramienta de asistencia para la generación de código.

Asimismo, permitió adquirir conocimientos prácticos sobre el uso de GitHub, Visual Studio Code, Python, entornos virtuales, bibliotecas de aprendizaje automático y sistemas de recomendación.

Durante el proceso se presentaron dificultades técnicas relacionadas con la configuración de Python y la instalación de dependencias, las cuales fueron identificadas y solucionadas progresivamente.

Finalmente, se consiguió ejecutar un sistema funcional de recomendación de productos, demostrando la aplicación práctica de herramientas de inteligencia artificial y la importancia de revisar, comprender, probar y documentar el código generado.

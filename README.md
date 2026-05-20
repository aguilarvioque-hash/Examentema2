# Examen Práctico Tema 2

Aplicación Streamlit desarrollada como examen práctico del Tema 2.

## Descripción

Esta app genera una credencial corporativa a partir de datos ingresados por el usuario y una imagen de perfil. Permite ver una vista previa y descargar la credencial en formato PNG.

## Archivos principales

- `app.py` - aplicación Streamlit principal
- `requirements.txt` - dependencias para ejecutar la app
- `.streamlit/config.toml` - configuración opcional de Streamlit

## Requisitos

- Python 3.10+ (recomendado)
- Streamlit
- Pillow

## Ejecución local

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecutar la app:
   ```bash
   streamlit run app.py
   ```

## Despliegue en Streamlit Community Cloud

1. Crear un repositorio público en GitHub.
2. Subir los archivos del proyecto.
3. En Streamlit Community Cloud, conectar el repositorio de GitHub.
4. Configurar la app con el archivo `app.py`.
5. Ejecutar el despliegue.

## Notas

- El archivo `InventarioTechZone.xlsx` no es necesario para el despliegue de la app Streamlit.
- El `README.md` explica cómo correr la aplicación y cómo desplegarla.

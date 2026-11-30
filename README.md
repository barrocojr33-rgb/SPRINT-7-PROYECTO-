# Panel de anuncios de venta de coches

Aplicación web hecha con [Streamlit](https://streamlit.io/) que permite explorar un conjunto de datos de anuncios de venta de coches usados mediante gráficos interactivos de [plotly](https://plotly.com/python/).

## ¿Qué hace la aplicación?

- Muestra un encabezado y una breve descripción del conjunto de datos.
- **Botón "Construir histograma"**: dibuja un histograma con la distribución del odómetro (kilometraje) de los vehículos.
- **Botón "Construir gráfico de dispersión"**: dibuja un gráfico de dispersión que relaciona el odómetro con el precio.

Los gráficos son interactivos: se puede hacer zoom, pasar el cursor sobre los puntos para ver sus valores y descargar la imagen.

## Aplicación desplegada

La aplicación está disponible en Render: [https://APP_NAME.onrender.com/](https://sprint-7-proyecto-6kn7.onrender.com)

> Nota: en el nivel gratuito de Render la aplicación se "duerme" tras unos minutos de inactividad. Si no carga, actualiza la página unas cuantas veces para que se despierte.

## Estructura del repositorio

| Archivo | Descripción |
|---|---|
| `app.py` | Código de la aplicación web con Streamlit |
| `vehicles_us.csv` | Conjunto de datos de anuncios de venta de coches |
| `requirements.txt` | Librerías necesarias para ejecutar la aplicación |
| `notebooks/EDA.ipynb` | Análisis exploratorio de datos |

## Cómo ejecutarla en tu computadora

1. Clona el repositorio y entra en la carpeta del proyecto.
2. Crea y activa un entorno virtual.
3. Instala las dependencias:

   ```
   pip install -r requirements.txt
   ```

4. Inicia la aplicación:

   ```
   streamlit run app.py
   ```

## Tecnologías

Python, pandas, plotly y Streamlit. Desplegada en Render.

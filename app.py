import pandas as pd
import plotly.express as px
import streamlit as st

# Leer los datos del archivo CSV
car_data = pd.read_csv('vehicles_us.csv')

st.header('Anuncios de venta de coches')
st.write(
    'Explora el conjunto de datos de anuncios de venta de coches '
    'con gráficos interactivos de plotly.'
)

# Botón para construir el histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Creación de un histograma para la columna odómetro')
    fig = px.histogram(car_data, x='odometer')
    fig.update_layout(title_text='Distribución del odómetro')
    st.plotly_chart(fig, width='stretch')

# Botón para construir el gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Creación de un gráfico de dispersión: odómetro vs. precio')
    fig = px.scatter(car_data, x='odometer', y='price')
    fig.update_layout(title_text='Odómetro vs. precio')
    st.plotly_chart(fig, width='stretch')

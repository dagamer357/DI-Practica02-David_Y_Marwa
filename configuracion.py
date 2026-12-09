
import streamlit as st

from langchain_google_genai import ChatGoogleGenerativeAI


MODELOS = {
    "Google Gemini": ["gemini-3.8-flash"]
}


def mostrar_configuracion():

    st.sidebar.header("Configuración")

    proveedor = st.sidebar.selectbox(
        "Proveedor",
        list(MODELOS.keys())
    )

    nombre_modelo = st.sidebar.selectbox(
        "Modelo",
        MODELOS[proveedor]
    )

    temperatura = st.sidebar.slider(
        "Temperatura",
        0.0,
        1.0,
        0.5,
        0.1
    )

    nivel_explicacion = st.sidebar.selectbox(
        "Nivel de explicación",
        ["Sencillo", "Normal", "Detallado"]
    )

    return proveedor, nombre_modelo, temperatura, nivel_explicacion


def crear_modelo(proveedor, nombre_modelo, temperatura):

    if proveedor == "Google Gemini":

        return ChatGoogleGenerativeAI(
            model=nombre_modelo,
            temperature=temperatura
        )

    raise ValueError("Proveedor de IA no válido.")

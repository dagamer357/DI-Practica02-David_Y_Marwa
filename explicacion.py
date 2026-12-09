
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def mostrar_explicacion(modelo, documento, ficha, nivel):

    st.subheader("Explicación de la notificación")

    prompt = ChatPromptTemplate.from_messages([
        ("system", """
        Explica la notificación administrativa con palabras sencillas.

        Adapta la explicación al nivel seleccionado:
        - Breve: solo la información importante.
        - Normal: información, opciones y plazos.
        - Detallado: explica todas las partes del documento.

        Indica qué ha ocurrido, qué debe hacer el usuario,
        cuánto debe pagar y las consecuencias de no actuar.

        No inventes información.
        Distingue los días naturales de los hábiles.
        """),
        ("human", """
        Documento: {documento}
        Ficha: {ficha}
        Nivel: {nivel}
        """)
    ])

    cadena = prompt | modelo | StrOutputParser()

    # Generar solamente cuando cambia el nivel
    if ("explicacion" not in st.session_state
            or st.session_state.get("nivel_anterior") != nivel):

        try:
            respuesta = st.write_stream(
                cadena.stream({
                    "documento": documento,
                    "ficha": ficha.model_dump_json(),
                    "nivel": nivel
                })
            )

            st.session_state.explicacion = respuesta
            st.session_state.nivel_anterior = nivel

        except Exception:
            st.error("Error al generar la explicación.")
            st.info("Comprueba la configuración de la API.")

    else:
        st.markdown(st.session_state.explicacion)

import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def mostrar_explicacion(modelo, documento, ficha, nivel):

    st.subheader("Explicación de la notificación")

    prompt = ChatPromptTemplate.from_messages([
        ("system", """
        Explica la notificación administrativa con palabras sencillas.

        Adapta la explicación al nivel seleccionado:
        - Sencillo: solo la información importante.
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

    if (
        not st.session_state.get("explicacion")
        or st.session_state.get("nivel_explicacion_generada") != nivel
    ):
        try:
            with st.spinner("Generando explicación..."):
                respuesta = st.write_stream(
                    cadena.stream({
                        "documento": documento,
                        "ficha": ficha.model_dump_json(),
                        "nivel": nivel
                    })
                )

            st.session_state.explicacion = respuesta
            st.session_state.nivel_explicacion_generada = nivel

        except Exception as e:
            st.error("Error al generar la explicación.")
            st.info(f"Detalle del error: {e}")

    else:
        st.markdown(st.session_state.explicacion)
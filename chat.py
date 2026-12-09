
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser


def mostrar_chat(modelo, documento, ficha):

    st.subheader("Preguntas sobre la notificación")

    # Inicializar el historial del chat
    if "historial" not in st.session_state:
        st.session_state.historial = []

    # Plantilla de instrucciones
    prompt = ChatPromptTemplate.from_messages([
        ("system", """
        Eres un asistente que ayuda a entender
        notificaciones administrativas.

        Responde con un lenguaje sencillo.
        Utiliza únicamente la información del documento
        y de la ficha.

        Si la respuesta no aparece en el documento,
        indícalo claramente.
        No inventes información.

        Documento: {documento}
        Ficha: {ficha}
        """),
        MessagesPlaceholder(variable_name="historial"),
        ("human", "{pregunta}")
    ])

    cadena = prompt | modelo | StrOutputParser()

    # Mostrar el historial de la conversación
    for mensaje in st.session_state.historial:

        if isinstance(mensaje, HumanMessage):
            rol = "user"
        else:
            rol = "assistant"

        with st.chat_message(rol):
            st.markdown(mensaje.content)

    # Cuadro para introducir preguntas
    pregunta = st.chat_input(
        "Escribe tu pregunta sobre la notificación..."
    )

    if pregunta:

        with st.chat_message("user"):
            st.markdown(pregunta)

        try:
            with st.chat_message("assistant"):
                respuesta = st.write_stream(
                    cadena.stream({
                        "documento": documento,
                        "ficha": ficha.model_dump_json(),
                        "historial": st.session_state.historial,
                        "pregunta": pregunta
                    })
                )

            # Guardar la pregunta y la respuesta
            st.session_state.historial.append(
                HumanMessage(content=pregunta)
            )

            st.session_state.historial.append(
                AIMessage(content=respuesta)
            )

        except Exception:
            st.error("Error al responder a la pregunta.")
            st.info("Comprueba la configuración de la API.")

import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def mostrar_borrador(modelo, documento, ficha):

    st.subheader("Borrador de respuesta")
    st.info("Revisa el escrito antes de presentarlo.")

    # Formulario de datos
    with st.form("formulario_borrador"):

        tipo = st.selectbox(
            "Tipo de escrito",
            [
                "Alegaciones",
                "Solicitud de aplazamiento",
                "Solicitud de ampliación de plazo",
                "Recurso de reposición"
            ]
        )

        nombre = st.text_input("Nombre y apellidos")
        dni = st.text_input("DNI")
        domicilio = st.text_input("Domicilio")
        motivos = st.text_area("Motivos de la solicitud")

        generar = st.form_submit_button("Generar borrador")

    # Plantilla para generar el escrito
    prompt = ChatPromptTemplate.from_messages([
        ("system", """
        Eres un asistente que redacta escritos administrativos
        con un lenguaje formal y claro.

        El escrito debe contener:

        - Organismo destinatario.
        - Datos del solicitante.
        - Referencia del expediente.
        - EXPONE.
        - SOLICITA.
        - Lugar, fecha y firma.

        No inventes datos personales ni motivos.
        Si falta algún dato, déjalo entre corchetes,
        por ejemplo [DNI], [NOMBRE] o [DOMICILIO].

        Respeta las condiciones de la notificación.
        Advierte si el tipo de escrito no está previsto
        en el documento.
        """),
        ("human", """
        Documento: {documento}
        Ficha: {ficha}
        Referencia: {referencia}

        Tipo de escrito: {tipo}
        Nombre: {nombre}
        DNI: {dni}
        Domicilio: {domicilio}
        Motivos: {motivos}
        """)
    ])

    cadena = prompt | modelo | StrOutputParser()

    # Generar el borrador
    if generar:

        try:
            respuesta = st.write_stream(
                cadena.stream({
                    "documento": documento,
                    "ficha": ficha.model_dump_json(),
                    "referencia": ficha.referencia or "[REFERENCIA]",
                    "tipo": tipo,
                    "nombre": nombre.strip() or "[NOMBRE]",
                    "dni": dni.strip() or "[DNI]",
                    "domicilio": domicilio.strip() or "[DOMICILIO]",
                    "motivos": motivos.strip() or "[MOTIVOS]"
                })
            )

            st.session_state.borrador = respuesta

        except Exception:
            st.error("Error al generar el borrador.")
            st.info("Comprueba la configuración de la API.")

    elif st.session_state.get("borrador"):
        st.markdown(st.session_state.borrador)

    # Descargar el borrador generado
    if st.session_state.get("borrador"):

        st.download_button(
            label="Descargar borrador",
            data=st.session_state.borrador,
            file_name="borrador_respuesta.txt",
            mime="text/plain"
        )

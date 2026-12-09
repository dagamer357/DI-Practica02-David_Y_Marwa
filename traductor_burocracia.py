import streamlit as st

from configuracion import mostrar_configuracion, crear_modelo
from extraccion import extraer_ficha
from ficha import mostrar_ficha
from explicacion import mostrar_explicacion
from chat import mostrar_chat
from borrador import mostrar_borrador

st.set_page_config(page_title="Traductor de burocracia", page_icon="📄")

st.title("📄 Traductor de burocracia")
st.markdown("Comprende tus notificaciones administrativas de forma sencilla.")

st.warning("Esta herramienta es orientativa y no sustituye el asesoramiento de un profesional.")

datos_iniciales = {
    "documento": None,
    "ficha": None,
    "explicacion": None,
    "nivel_explicacion_generada": None,
    "mensajes": [],
    "borrador": None
}

for clave, valor in datos_iniciales.items():
    if clave not in st.session_state:
        st.session_state[clave] = valor

def reiniciar():
    for clave in (
        "documento",
        "ficha",
        "explicacion",
        "nivel_explicacion_generada",
        "mensajes",
        "borrador",
        "texto_manual",
        "archivo_notificacion"
    ):
        st.session_state.pop(clave, None)


proveedor, nombre_modelo, temperatura, nivel_explicacion = mostrar_configuracion()


if st.session_state.ficha is None:

    st.subheader("Nueva notificación")

    archivo = st.file_uploader(
        "Sube una notificación (.txt o .md)",
        type=["txt", "md"],
        key="archivo_notificacion"
    )

    texto_manual = st.text_area(
        "O pega aquí el contenido de la notificación",
        height=200,
        key="texto_manual"
    )

    if st.button("Analizar", type="primary"):

        try:
            documento = archivo.getvalue().decode("utf-8") if archivo else texto_manual.strip()

            if not documento.strip():
                st.warning("Debes subir un documento o pegar su contenido.")

            else:
                modelo_extraccion = crear_modelo(proveedor, nombre_modelo, 0)

                with st.spinner("Analizando la notificación..."):
                    ficha = extraer_ficha(documento, modelo_extraccion)

                st.session_state.documento = documento
                st.session_state.ficha = ficha

                st.rerun()

        except Exception as e:
            st.error("No se ha podido analizar la notificación.")
            st.info(f"Detalle del error: {e}")

else:

    modelo = crear_modelo(proveedor, nombre_modelo, temperatura)

    documento = st.session_state.documento
    ficha = st.session_state.ficha

    tab_ficha, tab_explicacion, tab_chat, tab_borrador = st.tabs([
        "Ficha",
        "Explicación",
        "Preguntas",
        "Borrador de respuesta"
    ])

    with tab_ficha:
        mostrar_ficha(ficha)

    with tab_explicacion:
        mostrar_explicacion(
            modelo,
            documento,
            ficha,
            nivel_explicacion
        )

    with tab_chat:
        mostrar_chat(
            modelo,
            documento,
            ficha
        )

    with tab_borrador:
        mostrar_borrador(
            modelo,
            documento,
            ficha
        )

    st.button("Analizar otra notificación", on_click=reiniciar)
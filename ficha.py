import streamlit as st


def mostrar_ficha(ficha):

    st.subheader(f"{ficha.tipo_tramite} - {ficha.organismo}")

    st.write(ficha.resumen)

    importe = f"{ficha.importe:.2f} €".replace(".", ",") if ficha.importe is not None else "No indicado"
    importe_reducido = f"{ficha.importe_reducido:.2f} €".replace(".", ",") if ficha.importe_reducido is not None else "No indicado"

    if ficha.fecha_limite:
        plazo = f"Fecha límite: {ficha.fecha_limite}"
    elif ficha.plazo_dias is not None:
        plazo = f"{ficha.plazo_dias} días {ficha.tipo_plazo}".strip()
    else:
        plazo = "No indicado"

    columnas = st.columns(3)

    columnas[0].metric("Importe", importe)
    columnas[1].metric("Importe reducido", importe_reducido)
    columnas[2].metric("Plazo", plazo)

    st.write(f"**Referencia:** {ficha.referencia or 'No indicada'}")
    st.write(f"**Fecha de notificación:** {ficha.fecha_notificacion or 'No indicada'}")

    if ficha.urgencia == "alta":
        st.error("Urgencia alta: es importante actuar cuanto antes.")
    elif ficha.urgencia == "media":
        st.warning("Urgencia media: revisa el plazo disponible.")
    else:
        st.success("Urgencia baja: no se indica una situación urgente.")

    st.markdown("**Acción requerida**")
    st.write(ficha.accion_requerida or "No indicada")

    st.markdown("**Consecuencias**")
    st.write(ficha.consecuencias or "No indicadas")

    st.markdown("**Opciones disponibles**")

    for opcion in ficha.opciones:
        st.write(f"- {opcion}")
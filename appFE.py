import streamlit as st
from PIL import Image

from calculoFE import factor_combinado

logo = Image.open("logo.png")


def main():

    st.set_page_config(
        page_title="Factor de Escala",
        page_icon=logo,
        initial_sidebar_state="collapsed"
    )

    st.title("📐 CÁLCULO DE FACTOR DE ESCALA EN COLOMBIA")

    st.info(
        "Aplicación para el cálculo del factor combinado "
        "(factor de proyección × factor de altura)."
    )

    st.warning(
        "Actualmente solo funciona para sistemas Transversa de Mercator (TM)."
    )

    st.markdown("### Datos de entrada")

    col1, col2 = st.columns(2)

    with col1:
        lat = st.number_input(
            "Latitud (°)",
            format="%.8f"
        )

        lon = st.number_input(
            "Longitud (°)",
            format="%.8f"
        )

    with col2:
        h = st.number_input(
            "Altura elipsoidal (m)",
            min_value=0.0,
            format="%.3f"
        )

        sistemas = {
            "MAGNA-SIRGAS Bogotá (EPSG:3116)": 3116,
            "MAGNA-SIRGAS Origen Nacional (EPSG:9377)": 9377,
            "MAGNA-SIRGAS Oeste (EPSG:3115)": 3115
        }

        sistema_nombre = st.selectbox(
            "Sistema de referencia",
            list(sistemas.keys())
        )

    if st.button(
        "Calcular Factor de Escala",
        use_container_width=True
    ):

        try:

            k_total, k_proy, k_alt = factor_combinado(
                lon,
                lat,
                h,
                sistemas[sistema_nombre]
            )

            st.success(
                "Factor de escala calculado correctamente."
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Factor Combinado",
                f"{k_total:.8f}"
            )

            col2.metric(
                "Factor Proyección",
                f"{k_proy:.8f}"
            )

            col3.metric(
                "Factor Altura",
                f"{k_alt:.8f}"
            )

        except Exception as e:

            st.error(
                f"No fue posible realizar el cálculo: {e}"
            )

    st.divider()

    st.caption(
        "Desarrollado por Alejandro López Bayona"
    )


if __name__ == "__main__":
    main()
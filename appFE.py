import streamlit as st
import pandas as pd
from PIL import Image
from calculoFE import factor_combinado


df = pd.read_csv('datos.csv')

logo = Image.open("logo.png")

def main():
    st.set_page_config(page_title='Factor de Escala', page_icon=logo,
                       initial_sidebar_state="collapsed")
    
    st.title("CÁLCULO DE FACTOR DE ESCALA EN COLOMBIA")
    st.header("Esto sirve para calcular el factor de escala")
    st.subheader("Por ahora solo sirve para caclular el factor de escala de una proyección transversa de Mercator")
    st.text(" Tiene que saber el punto de origen y el sistema de coordenadas")
    st.markdown("Hola  Alejandro  López  Bayona")
    st.success("Factor de Escala cálculado correctamente")
    st.warning("Solo sirve para sistema de coordenadas TM")
    lat = st.number_input("ingrese la latitud de origen: ")
    lon = st.number_input("ingrese la longitud de origen: ")
    h = st.number_input("ingrese la altura elipsoidal de origen: ")
    #st.info("")
    #st.error("")
    #st.exception("")
    crs_proyectado = st.selectbox(
        "Sistema de referencia",
        [
            3116,
            9377,
            3115
        ]
    )

    if st.button("Calcular"):

        resultado = factor_combinado(
            lon,
            lat,
            h,
            crs_proyectado
        )

    st.success(f"Factor combinado: {k_total}")
    #st.write(4/2)
    #st.dataframe(df)

if __name__ == '__main__':
    main()


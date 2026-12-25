import streamlit as st

st.title("Simulador de pelotas")

color = st.selectbox("Color", ["red", "blue", "green"])
diametro = st.slider("Tamaño de la pelota", min_value=30, max_value=250, value=150)
x = st.slider("Posicion Horizontal", min_value=0, max_value=300, value=50)
y = st.slider("Posicion Vertical", min_value=0, max_value=200, value=50)

st.markdown(f"""
<div style="
    margin-top: {y}px;
    margin-left: {x}px;
    width: {diametro}px;
    height: {diametro}px;
    background-color: {color};
    border-radius: 50%;
"></div>
""", unsafe_allow_html=True)
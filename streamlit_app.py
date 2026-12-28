import streamlit as st

st.title("Simulador de pelotas")

color = st.selectbox("Color", ["red", "blue", "green"])
diametro = st.slider("Tamaño de la pelota", min_value=30, max_value=250, value=150)
x = st.slider("Posicion Horizontal", min_value=0, max_value=300, value=50)

if "y" not in st.session_state:
    st.session_state.y = 50

if "velocidad_y" not in st.session_state:
    st.session_state.velocidad_y = 0

gravedad = 2

if st.button("Dejar caer"):
    st.session_state.velocidad_y = st.session_state.velocidad_y + gravedad
    st.session_state.y = st.session_state.y + st.session_state.velocidad_y

    if st.session_state.y >= 200:
        st.session_state.y = 200
        st.session_state.velocidad_y = -st.session_state.velocidad_y 

y = st.session_state.y

st.write("Posición vertical:", y)
st.write("Velocidad:", st.session_state.velocidad_y)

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
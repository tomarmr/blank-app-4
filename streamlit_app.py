import streamlit as st
import time

st.title("Simulador de pelotas")

color = st.selectbox("Color", ["red", "blue", "green"])

diametro = st.slider("Tamaño de la pelota", 30, 250, 150)

x = st.slider("Posición horizontal", 0, 300, 50)

altura_caja = 450
suelo = altura_caja - diametro

elasticidad = st.slider(
    "Elasticidad", 0.0, 1.0, 0.8, step=0.1
)

gravedad = 500

# Guardar los valores iniciales
if "y" not in st.session_state:
    st.session_state.y = 50

if "velocidad_y" not in st.session_state:
    st.session_state.velocidad_y = 0

# Activar o pausar
activo = st.checkbox("Activar simulación")

# Reiniciar la pelota
if st.button("Reiniciar"):
    st.session_state.y = 50
    st.session_state.velocidad_y = 0
    st.session_state.pop("ultimo_tiempo", None)

# Simulación automática
@st.fragment(run_every=0.05 if activo else None)
def simulacion():

    if activo:
        ahora = time.perf_counter()

        if "ultimo_tiempo" not in st.session_state:
            st.session_state.ultimo_tiempo = ahora

        dt = ahora - st.session_state.ultimo_tiempo
        st.session_state.ultimo_tiempo = ahora

        # Limitar el tiempo máximo de cada paso
        dt = min(dt, 0.1)

        # Aplicar gravedad y movimiento
        st.session_state.velocidad_y += gravedad * dt
        st.session_state.y += st.session_state.velocidad_y * dt

        # Rebote contra el suelo
        if st.session_state.y >= suelo:
            st.session_state.y = suelo
            st.session_state.velocidad_y *= -elasticidad

    else:
        st.session_state.pop("ultimo_tiempo", None)

    y = st.session_state.y

    # Mostrar los valores
    st.write("Posición vertical:", round(y, 1))
    st.write("Velocidad:", round(st.session_state.velocidad_y, 1))

    # Dibujar la pelota
    st.markdown(
        f'<div style="position: relative; width: 600px; '
        f'height: {altura_caja}px; border: 2px solid gray; '
        f'overflow: hidden;">'
        f'<div style="position: absolute; top: {y}px; left: {x}px; '
        f'width: {diametro}px; height: {diametro}px; '
        f'background-color: {color}; border-radius: 50%;"></div>'
        f'</div>',
        unsafe_allow_html=True
    )


simulacion()

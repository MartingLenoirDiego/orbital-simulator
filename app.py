import streamlit as st
from modules.solar_system import build_solar_system
from utils.constants import PLANETS
from streamlit_autorefresh import st_autorefresh

st.set_page_config(
    page_title="Orbital Simulator",
    page_icon="🪐",
    layout="wide"
)

st.title("🪐 Orbital Simulator")
st.markdown("Simulation des orbites planétaires basée sur les lois de Kepler")

col1, col2 = st.columns([3, 1])

with col2:
    st.subheader("⚙️ Paramètres")

    selected_planets = st.multiselect(
        "Planètes à afficher",
        options=list(PLANETS.keys()),
        default=list(PLANETS.keys())
    )

    t_days = st.slider(
        "Jour depuis J2000",
        min_value=0,
        max_value=60000,
        value=0,
        step=10,
        key="t_days"
    )

    animate = st.checkbox("▶️ Animer", value=False)

    speed = st.select_slider(
        "Vitesse (jours/tick)",
        options=[1, 5, 10, 30, 50, 100],
        value=10
    ) if animate else 10

if animate:
    st_autorefresh(interval=100, key="orbit_refresh")
    if "t_current" not in st.session_state:
        st.session_state.t_current = t_days
    st.session_state.t_current = (st.session_state.t_current + speed) % 60000
    t_days = st.session_state.t_current

with col1:
    fig = build_solar_system(t_days=t_days, selected_planets=selected_planets)
    st.plotly_chart(fig, use_container_width=True, key=f"orbit_{t_days}")
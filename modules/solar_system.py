import plotly.graph_objects as go
import numpy as np
from physics.kepler import compute_orbit, compute_planet_position
from utils.constants import PLANETS, SUN

def build_solar_system(t_days=0, selected_planets=None):
    if selected_planets is None:
        selected_planets = list(PLANETS.keys())

    fig = go.Figure()

    # Soleil
    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode="markers",
        marker=dict(size=SUN["size"], color=SUN["color"], symbol="circle"),
        name="Soleil",
        hovertemplate="<b>Soleil</b><extra></extra>"
    ))

    for name, planet in PLANETS.items():
        if name not in selected_planets:
            continue

        # Orbite
        x_orbit, y_orbit = compute_orbit(planet["a"], planet["e"])
        fig.add_trace(go.Scatter(
            x=x_orbit, y=y_orbit,
            mode="lines",
            line=dict(color=planet["color"], width=1, dash="dot"),
            name=f"Orbite {name}",
            hoverinfo="skip",
            showlegend=False
        ))

        # Position actuelle
        x, y = compute_planet_position(planet["a"], planet["e"], planet["period"], t_days)
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode="markers+text",
            marker=dict(size=planet["size"], color=planet["color"]),
            text=[name],
            textposition="top center",
            name=name,
            hovertemplate=f"<b>{name}</b><br>x: %{{x:.3f}} AU<br>y: %{{y:.3f}} AU<extra></extra>"
        ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#0a0a1a",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x"),
        showlegend=True,
        margin=dict(l=0, r=0, t=0, b=0),
        height=650
    )

    return fig
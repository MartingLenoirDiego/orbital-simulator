import numpy as np
from utils.constants import AU

def compute_orbit(a, e, num_points=1000):
    """
    Calcule les points d'une orbite elliptique selon les lois de Kepler.
    a : demi-grand axe en AU
    e : excentricité
    """
    theta = np.linspace(0, 2 * np.pi, num_points)
    r = a * (1 - e**2) / (1 + e * np.cos(theta))

    x = r * np.cos(theta)
    y = r * np.sin(theta)

    return x, y

def compute_planet_position(a, e, period_days, t_days):
    """
    Calcule la position d'une planète à un instant t (en jours)
    en utilisant l'anomalie moyenne et l'équation de Kepler.
    """
    M = 2 * np.pi * (t_days % period_days) / period_days

    # Résolution itérative de l'équation de Kepler : M = E - e*sin(E)
    E = M
    for _ in range(100):
        E = M + e * np.sin(E)

    # Coordonnées dans le plan orbital
    x = a * (np.cos(E) - e)
    y = a * np.sqrt(1 - e**2) * np.sin(E)

    return x, y
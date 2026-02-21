
G = 6.674e-11        # Constante gravitationnelle (m³/kg/s²)
AU = 1.496e11        # Unité astronomique (m)
DAY = 86400          # Seconde par jour

# Données des planètes du système solaire
# (masse en kg, demi-grand axe en AU, excentricité, période en jours)
PLANETS = {
    "Mercure": {"mass": 3.285e23, "a": 0.387, "e": 0.206, "period": 87.97,  "color": "#b5b5b5", "size": 4},
    "Vénus":   {"mass": 4.867e24, "a": 0.723, "e": 0.007, "period": 224.70, "color": "#e8cda0", "size": 6},
    "Terre":   {"mass": 5.972e24, "a": 1.000, "e": 0.017, "period": 365.25, "color": "#4fa3e0", "size": 6},
    "Mars":    {"mass": 6.390e23, "a": 1.524, "e": 0.093, "period": 686.97, "color": "#c1440e", "size": 5},
    "Jupiter": {"mass": 1.898e27, "a": 5.203, "e": 0.049, "period": 4332.59,"color": "#c88b3a", "size": 12},
    "Saturne": {"mass": 5.683e26, "a": 9.537, "e": 0.057, "period": 10759.22,"color": "#e4d191","size": 10},
    "Uranus":  {"mass": 8.681e25, "a": 19.19, "e": 0.046, "period": 30688.5, "color": "#7de8e8", "size": 8},
    "Neptune": {"mass": 1.024e26, "a": 30.07, "e": 0.010, "period": 60182.0, "color": "#3f54ba", "size": 8},
}

SUN = {"mass": 1.989e30, "color": "#FDB813", "size": 20}
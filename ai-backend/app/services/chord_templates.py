import numpy as np

CHORD_TEMPLATES = {
    # Major chords
    "C":  np.array([1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0]),
    "D": np.array([0.2, 0.1, 1.0, 0.1, 0.2, 0.2, 0.8, 0.3, 0.3, 1.0, 0.1, 0.1]),
    "E": np.array([0.2, 0.1, 1.0, 0.2, 0.8, 0.3, 0.1, 0.2, 1.0, 0.2, 0.1, 0.8]),
    "F":  np.array([0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0]),
    "G": np.array([0.1, 0, 0, 0, 0.9, 0, 0.2, 0.7, 1, 0.1, 0.3, 0]),
    "A":  np.array([1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]),
    "B":  np.array([0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0]),
    # Minor chords
    "Am": np.array([1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0]),
    "Bm": np.array([0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]),
    "Cm": np.array([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0]),
    "Dm": np.array([0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0]),
    "Em": np.array([0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0]),
    "Fm": np.array([0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1]),
    "Gm": np.array([1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0]),
}

CHORD_TYPES = {
    name: "major" if not name.endswith("m") else "minor"
    for name in CHORD_TEMPLATES
}

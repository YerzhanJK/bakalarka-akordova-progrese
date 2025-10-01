import numpy as np

# Простейшие мажорные и минорные шаблоны
def create_chroma_template(tonic_index, is_minor=False):
    template = np.zeros(12)
    if is_minor:
        intervals = [0, 3, 7]  # Тоника, малая терция, квинта
    else:
        intervals = [0, 4, 7]  # Тоника, большая терция, квинта

    for i in intervals:
        template[(tonic_index + i) % 12] = 1
    return template / np.linalg.norm(template)  # нормализация

chord_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
chord_templates = {}

for i, name in enumerate(chord_names):
    chord_templates[name] = create_chroma_template(i, is_minor=False)
    chord_templates[name + "m"] = create_chroma_template(i, is_minor=True)

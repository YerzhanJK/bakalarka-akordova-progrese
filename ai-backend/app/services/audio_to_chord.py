import librosa
import librosa.display
import numpy as np
import matplotlib.pyplot as plt
import os

from app.services.chord_templates import chord_templates

def detect_chord_from_audio(audio_path: str) -> str:
    y, sr = librosa.load(audio_path, sr=None)

    # Энергия сигнала
    rms = librosa.feature.rms(y=y)[0]
    times = librosa.frames_to_time(range(len(rms)), sr=sr)

    # Хромаграмма
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)

    # Среднее по времени
    avg_chroma = np.mean(chroma, axis=1)
    avg_chroma /= np.linalg.norm(avg_chroma) + 1e-6

    # Сравнение с шаблонами
    scores = {name: np.dot(template, avg_chroma) for name, template in chord_templates.items()}
    best_match = max(scores, key=scores.get)

    # Визуализация
    fig, axs = plt.subplots(2, 1, figsize=(10, 6))

    axs[0].set_title("RMS energie signálu")
    axs[0].plot(rms, label="RMS")
    axs[0].axhline(y=0.07, color='r', linestyle='--', label="Threshold")
    axs[0].legend()

    axs[1].set_title("🎹 Chroma")
    librosa.display.specshow(chroma, y_axis='chroma', x_axis='time', sr=sr, ax=axs[1])

    plt.tight_layout()
    plt.show()

    print(f"🎯 Top-3 shody:")
    for name, score in sorted(scores.items(), key=lambda x: x[1], reverse=True)[:3]:
        print(f" - {name}: {score:.4f}")

    return best_match

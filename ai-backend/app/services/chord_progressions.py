from app.services.chord_templates import CHORD_TYPES

CHORD_PROGRESSIONS_MAJOR = {
  "C": [ "C" ,"G", "Am", "F"],
  "D": ["D", "A", "Em", "G"],
  "E": ["E", "B", "F#m", "A"],
  "F": ["Dm", "Gm", "C", "Bb"],
  "G": ["Em", "Am", "D", "C"],
  "A": ["F#m", "Bm", "E", "D"],
  "B": ["G#m", "C#m", "F#", "E"],
}

CHORD_PROGRESSIONS_MINOR = {
  "Am": ["Dm", "G", "C", "F"],
  "Bm": ["Em", "A", "D", "G"],
  "Cm": ["Fm", "A#", "D#", "G#"],
  "Dm": ["Gm", "C", "F", "Bb"],
  "Em": ["Am", "D", "G", "C"],
  "Fm": ["A#m", "D#", "G#", "C#"],
  "Gm": ["Cm", "F", "Bb", "Eb"],
}


def get_chord_progression(chord: str) -> list[str]:
  chord_type = CHORD_TYPES.get(chord)

  if chord_type == "major":
    return CHORD_PROGRESSIONS_MAJOR.get(chord, ["Нет рекомендаций"])
  elif chord_type == "minor":
    return CHORD_PROGRESSIONS_MINOR.get(chord, ["Нет рекомендаций"])
  else:
    return ["Нет рекомендаций"]

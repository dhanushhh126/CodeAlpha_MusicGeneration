
import json
import pickle
import numpy as np
import tensorflow as tf

from music21 import note, chord, stream, tempo

# Load trained model
model = tf.keras.models.load_model("output/music_model.keras")

# Load note mapping
with open("output/note_mapping.pkl", "rb") as file:
    note_to_int = pickle.load(file)

int_to_note = {v: k for k, v in note_to_int.items()}

# Load original note sequences
with open("output/note_sequences.json", "r") as file:
    sequences = json.load(file)

sequence_length = model.input_shape[1]

# Select a starting sequence
valid_sequences = [s for s in sequences if len(s) >= sequence_length]

seed = valid_sequences[np.random.randint(len(valid_sequences))]
start = np.random.randint(0, len(seed) - sequence_length + 1)

pattern = [note_to_int[n] for n in seed[start:start + sequence_length]]

# Generate new notes
generated_notes = []

for _ in range(100):
    prediction = model.predict(
        np.array([pattern]), verbose=0
    )[0]

    prediction = prediction / prediction.sum()
    next_note = np.random.choice(len(prediction), p=prediction)

    generated_notes.append(int_to_note[next_note])

    pattern = pattern[1:] + [next_note]

# Convert generated notes into MIDI
music = stream.Stream()
music.append(tempo.MetronomeMark(number=100))

for item in generated_notes:
    pitches = sorted(set(int(p) for p in item.split(".")))

    if len(pitches) == 1:
        music.append(note.Note(pitches[0], quarterLength=0.5))
    else:
        music.append(chord.Chord(pitches, quarterLength=0.5))

music.write("midi", fp="output/generated_music.mid")

print("Music generation completed!")
print("Saved as output/generated_music.mid")

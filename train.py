
import os
import json
from music21 import converter, note, chord

# Dataset location
DATASET_PATH = "music_data/maestro-v3.0.0"

# Output location
OUTPUT_PATH = "output"

os.makedirs(OUTPUT_PATH, exist_ok=True)

note_sequences = []

# Find MIDI files
midi_files = []

for root, dirs, files in os.walk(DATASET_PATH):
    for file in files:
        if file.endswith((".midi", ".mid")):
            midi_files.append(os.path.join(root, file))

print("Total MIDI files found:", len(midi_files))

# Initially process 100 files for testing
for index, file_path in enumerate(midi_files[:100]):

    try:
        print(f"Processing {index + 1}/100")

        music = converter.parse(file_path)
        elements = music.flatten().notes

        sequence = []

        for element in elements:

            if isinstance(element, note.Note):
                sequence.append(str(element.pitch.midi))

            elif isinstance(element, chord.Chord):
                pitches = sorted(
                    [p.midi for p in element.pitches]
                )
                sequence.append(".".join(map(str, pitches)))

        if len(sequence) > 10:
            note_sequences.append(sequence)

    except Exception as error:
        print("Skipped:", file_path, error)

# Save processed sequences
output_file = os.path.join(
    OUTPUT_PATH, "note_sequences.json"
)

with open(output_file, "w") as f:
    json.dump(note_sequences, f)

print("\nPreprocessing completed!")
print("Successful MIDI files:", len(note_sequences))
print("Saved to:", output_file)

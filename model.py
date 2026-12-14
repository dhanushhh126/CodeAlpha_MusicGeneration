
import json
import numpy as np
import pickle
import tensorflow as tf

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Embedding

# Load processed music sequences
with open("output/note_sequences.json", "r") as file:
    sequences = json.load(file)

# Convert notes and chords into unique tokens
notes = [item for sequence in sequences for item in sequence]

unique_notes = sorted(set(notes))

note_to_int = {
    note: number for number, note in enumerate(unique_notes)
}

# Prepare training data
sequence_length = 30

network_input = []
network_output = []

for sequence in sequences:
    encoded = [note_to_int[note] for note in sequence]

    for i in range(len(encoded) - sequence_length):
        network_input.append(encoded[i:i + sequence_length])
        network_output.append(encoded[i + sequence_length])

if not network_input:
    raise ValueError("Not enough notes to train the model.")

X = np.array(network_input)
y = np.array(network_output)

print("Training samples:", len(X))
print("Unique musical tokens:", len(unique_notes))

# Build LSTM neural network
model = Sequential([
    Embedding(
        input_dim=len(unique_notes),
        output_dim=64,
        input_length=sequence_length
    ),
    LSTM(64, return_sequences=True),
    Dropout(0.2),
    LSTM(64),
    Dense(64, activation="relu"),
    Dense(len(unique_notes), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.summary()

# Train the model
model.fit(
    X,
    y,
    epochs=5,
    batch_size=128,
    verbose=1
)

# Save trained model
model.save("output/music_model.keras")

# Save note mapping
with open("output/note_mapping.pkl", "wb") as file:
    pickle.dump(note_to_int, file)

print("\nModel training completed!")
print("Model saved successfully!")

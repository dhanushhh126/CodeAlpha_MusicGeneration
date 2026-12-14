# AI Music Generation using LSTM

## Project Overview
This project generates new musical note sequences using an LSTM deep learning model trained on MIDI music data.

## Technologies Used
- Python
- TensorFlow
- NumPy
- Music21
- Pretty MIDI
- MuseScore Studio

## Project Workflow
1. Collect MIDI files from the MAESTRO dataset.
2. Extract notes and chords using Music21.
3. Preprocess musical sequences.
4. Train an LSTM model using TensorFlow.
5. Generate new musical notes.
6. Save the generated composition as a MIDI file.
7. Export playable WAV audio using MuseScore Studio.

## Project Files
- `train.py` – MIDI preprocessing.
- `model.py` – LSTM model training.
- `generate.py` – Music generation.
- `play_music.py` – MIDI-to-audio conversion attempt.
- `output/` – Generated data, trained model and audio files.

## Output
The project generates a MIDI composition and WAV audio exports.

## Dataset
MAESTRO MIDI dataset.

## How to Run
Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scripts in order:

```bash
python train.py
python model.py
python generate.py
```

The generated MIDI file can be opened using MuseScore Studio.

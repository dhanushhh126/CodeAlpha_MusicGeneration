
import pretty_midi

# Load generated MIDI
midi = pretty_midi.PrettyMIDI("output/generated_music.mid")

# Convert MIDI to WAV
audio = midi.fluidsynth()

# Save audio
import scipy.io.wavfile

scipy.io.wavfile.write(
    "output/generated_music.wav",
    44100,
    (audio * 32767).astype("int16")
)

print("Audio saved successfully!")
print("File: output/generated_music.wav")

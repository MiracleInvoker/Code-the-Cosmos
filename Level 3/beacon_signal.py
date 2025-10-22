import numpy as np
from scipy.io.wavfile import write

# --- Parameters ---
FLAG = "FLAG"
CARRIER_FREQ = 4400  # Hz
SAMPLE_RATE = 44100  # Hz
DURATION_PER_CHAR = 0.2  # seconds per tone
PAUSE_DURATION = 0.5 # seconds of silence between tones
AMPLITUDE = np.iinfo(np.int16).max * 0.5 # For 16-bit audio

# --- Generation ---
full_signal = []
time_per_char = np.linspace(0., DURATION_PER_CHAR, int(SAMPLE_RATE * DURATION_PER_CHAR), endpoint = False)
pause_samples = np.zeros(int(SAMPLE_RATE * PAUSE_DURATION))

print("Generating Signal...")
for char in FLAG:
    # Get the ASCII value as the frequency shift
    ascii_val = ord(char)
    current_freq = CARRIER_FREQ + ascii_val
    
    # Generate the sine wave for this character
    sine_wave = np.sin(2 * np.pi * current_freq * time_per_char)
    
    # Append the tone and the pause
    full_signal.extend(sine_wave)
    full_signal.extend(pause_samples)
    print(f"Generated tone for '{char}' at {current_freq} Hz")

# Convert to a NumPy array
audio_signal = np.array(full_signal)

# Normalize to 16-bit integer values
audio_signal_normalized = audio_signal * AMPLITUDE
audio_signal_int16 = audio_signal_normalized.astype(np.int16)

# Write to a WAV file
output_filename = "beacon_signal.wav"
write(output_filename, SAMPLE_RATE, audio_signal_int16)

print(f"Beacon Signal created Successfully!")
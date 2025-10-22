import numpy as np
from scipy.io import wavfile

FILENAME = "beacon_signal.wav"
CARRIER_FREQ = 4400

TONE_DURATION = 0.2
PAUSE_DURATION = 0.5

def find_precise_peak_frequency(chunk, sample_rate):
    """
    Performs an FFT and uses quadratic interpolation to find a more
    accurate peak frequency than the standard FFT bin resolution allows.
    """
    N = len(chunk)
    
    # Perform FFT
    # Using np.hanning window to reduce spectral leakage for a cleaner peak.
    window = np.hanning(N)
    fft_result = np.fft.fft(chunk * window)
    fft_magnitudes = np.abs(fft_result[:N // 2])
    
    # Find the index of the peak bin
    peak_index = np.argmax(fft_magnitudes)
    
    # --- Quadratic Interpolation for a more precise peak ---
    # The true peak is likely between the max bin and its neighbors.
    # We fit a parabola to the three points to find the true maximum.
    # This significantly improves frequency accuracy.
    if 0 < peak_index < (N // 2 - 1):
        y0 = fft_magnitudes[peak_index - 1]
        y1 = fft_magnitudes[peak_index]
        y2 = fft_magnitudes[peak_index + 1]

        # Formula to find the offset from the integer peak_index
        # Using the log of magnitudes often gives a better parabolic shape.
        d = (np.log(y2) - np.log(y0)) / (2 * (2 * np.log(y1) - np.log(y0) - np.log(y2)))
        
        precise_index = peak_index + d
    else:
        # If the peak is at the edge, don't interpolate.
        precise_index = peak_index

    # Convert the precise index back to a frequency in Hertz (Hz)
    return precise_index * sample_rate / N

def solve_challenge():
    """
    Reads the audio file, processes it in chunks, and uses a high-precision
    frequency detection method to decode the flag.
    """
    print(f"[*] Analyzing signal from '{FILENAME}'...")


    sample_rate, audio_data = wavfile.read(FILENAME)
    print(f"[*] Signal loaded. Sample Rate: {sample_rate} Hz.")

    block_duration = TONE_DURATION + PAUSE_DURATION
    samples_per_block = int(block_duration * sample_rate)
    samples_per_tone = int(TONE_DURATION * sample_rate)
    
    print(f"[*] Slicing signal into blocks of {samples_per_block} samples.")
    
    decoded_string = ""

    # Iterate through the audio data, taking one block at a time.
    for i in range(0, len(audio_data), samples_per_block):
        block = audio_data[i : i + samples_per_block]
        
        # Isolate ONLY the part of the block that contains the tone.
        # This gives the FFT a much cleaner signal to analyze.
        tone_chunk = block[:samples_per_tone]

        if len(tone_chunk) < samples_per_tone * 0.9: # Ensure we have a full tone
            continue
        
        # Use our high-precision function to find the frequency.
        dominant_frequency = find_precise_peak_frequency(tone_chunk, sample_rate)
        
        # Decode the character from the frequency shift.
        ascii_offset = dominant_frequency - CARRIER_FREQ
        ascii_code = int(round(ascii_offset))

        if 32 <= ascii_code <= 126:
            decoded_char = chr(ascii_code)
            decoded_string += decoded_char

    print(f"[*] Decoded String: {decoded_string}")


solve_challenge()
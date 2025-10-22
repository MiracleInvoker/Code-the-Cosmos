# Challenge 3: Confusion Modulated

### Description
Trying to connect to the satellite we sent an audio signal to it's receivers, It's transmitters are programmed to send back the information codex ( The Crucial Information ) modulated over the carrier. Decode the signal to understand what the Satellite is trying to communicate to you.

- **[Challenge File](https://drive.google.com/drive/folders/1n5GSg0usDXJs4clOFLM0TPosxDKZlOya)**
- **Hint:** The modulated frequency (carrier) is `4400` Hz.

## Solution

The challenge provides an audio file (`beacon_signal.wav`) and a crucial hint: the carrier frequency is 4400 Hz. The title "Confusion Modulated" suggests a form of frequency modulation. The goal is to analyze the audio signal, identify the frequencies being transmitted, and decode the message.

The encoding scheme is a simple form of Frequency-Shift Keying (FSK). Each character of the flag is encoded as a distinct frequency tone. The formula for this is:

`Transmitted Frequency = Carrier Frequency + ASCII Value of Character`

To solve this, we need to reverse the process:

`ASCII Value = Detected Frequency - Carrier Frequency`

---

### Method 1: Manual Analysis with Audacity

A quick and visual way to solve this is by using audio analysis software like Audacity.

1.  **Open the File:** Load `beacon_signal.wav` into Audacity.
2.  **Switch to Spectrogram View:** Change the track view from "Waveform" to "Spectrogram". This allows you to see the frequencies over time. You will observe distinct horizontal lines (the tones) separated by gaps of silence.

    

3.  **Analyze Each Tone:**
    *   Select the first tone segment with your cursor.
    *   Go to **Analyze > Plot Spectrum...**. This will open a window showing the frequency components of your selection.
    *   Hover your mouse over the highest peak to get its precise frequency.

4.  **Decode the First Character:**
    *   The first tone's peak frequency will be around **4483 Hz**.
    *   Using our formula: `4483 - 4400 = 83`.
    *   The ASCII character for `83` is **'S'**.

5.  **Repeat for All Tones:** Repeat this process for each tone segment in the audio file. You will collect a sequence of ASCII values that spell out the flag.

---

### Method 2: Programmatic Solution with Python

A more precise and automated solution can be achieved with a Python script. The provided solve script demonstrates this perfectly.

#### Script Logic Breakdown:

1.  **Load Audio:** The script reads the `.wav` file to get the sample rate and audio data.
2.  **Slice the Signal:** It knows that each character is represented by a `0.2s` tone followed by a `0.5s` pause. It iterates through the audio file in chunks of `0.7s`.
3.  **Isolate the Tone:** Within each chunk, it isolates the first `0.2s` where the tone is present. This provides a clean signal for analysis and ignores the silence.
4.  **Frequency Analysis (FFT):** It performs a **Fast Fourier Transform (FFT)** on the tone chunk. The FFT converts the time-domain signal into the frequency domain, allowing us to see which frequency is dominant.
5.  **High-Precision Peak Finding:** The script uses a technique called **Quadratic Interpolation** to find the peak frequency with much higher accuracy than a standard FFT would allow. This corrects for small errors and ensures the detected frequency is very close to the true value.
6.  **Decode the Character:** It applies the decoding formula (`ascii_code = round(detected_frequency - 4400)`), converts the resulting ASCII code back to a character, and appends it to the result string.

#### Running the Solve Script:
```bash
python solve_script.py
```
**Output:**
```
[*] Analyzing signal from 'beacon_signal.wav'...
[*] Signal loaded. Sample Rate: 44100 Hz.
[*] Slicing signal into blocks of 30870 samples.
[*] Decoded String: SOS_FROM_DEEP_SPACE_4400
```

### The Flag

Both methods reveal the same message transmitted by the satellite.

**Flag:** `SOS_FROM_DEEP_SPACE_4400`
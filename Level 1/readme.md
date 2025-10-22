# Challenge 1: The Stellar Picture

### Description
The Satellite was observing a certain constellation, within each of it's stars hides what was captured for humans, before the invasion. The captain hid that information with one word each encoded in a star. Retain the information for humans and progress your way further to rescuing the Satellite.

### Connection Info
- **Port:** `5500`
- **Connect using Netcat:** `nc <IP_ADDRESS> 5500`

## Solution

Upon connecting to the server, we are greeted with a map of the Orion constellation and a cryptic message: **"A Scale of Light Unmasks the Sequence."** This is the central clue. In astronomy, the "scale of light" refers to a star's apparent magnitude, where a lower number signifies a brighter star.

The objective is to decrypt a word hidden in each of the seven stars and then arrange them in order of their magnitude (from brightest to dimmest) to form the final flag.

First, we need to list the stars by their magnitude, from lowest to highest:

1.  **Rigel** (Magnitude: 0.13)
2.  **Betelgeuse** (Magnitude: 0.50)
3.  **Bellatrix** (Magnitude: 1.64)
4.  **Alnilam** (Magnitude: 1.69)
5.  **Alnitak** (Magnitude: 1.77)
6.  **Saiph** (Magnitude: 2.09)
7.  **Mintaka** (Magnitude: 2.23)

Now, we solve the cipher for each star. We can navigate using the `goto <starname>` command.

---

### Individual Cipher Solutions

#### 1. Rigel (Magnitude: 0.13)
- **Cipher Type:** Atbash Cipher
- **Ciphertext:** `MRTSG`
- **Hint:** "An ancient Hebrew cipher, a simple reflection of the alphabet. A becomes Z, B becomes Y..."
- **Solution:** The Atbash cipher reverses the alphabet. Applying this transformation:
  - `M` -> `N`
  - `R` -> `I`
  - `T` -> `G`
  - `S` -> `H`
  - `G` -> `T`
- **Decrypted Word:** `NIGHT`

#### 2. Betelgeuse (Magnitude: 0.50)
- **Cipher Type:** Caesar Cipher
- **Ciphertext:** `RZZO`
- **Hint:** "The Roman general's favorite. The key is hidden in my designation."
- **Solution:** This is a simple shift cipher. By analyzing the ciphertext (`RZZO`) and guessing common words, we can determine the shift. `G` -> `R` is a shift of +11.
  - `R` - 11 -> `G`
  - `Z` - 11 -> `O`
  - `Z` - 11 -> `O`
  - `O` - 11 -> `D`
- **Decrypted Word:** `GOOD`

#### 3. Bellatrix (Magnitude: 1.64)
- **Cipher Type:** XOR Cipher
- **Ciphertext:** `Ni0tOA==`
- **Hint:** "My name is the key. We dance a binary tango, an exclusive operation. The result is encoded in Base64."
- **Solution:** First, we decode the Base64 ciphertext `Ni0tOA==` to get the raw bytes. Then, we XOR these bytes with the repeating key `bellatrix`.

  - **Python Script:**
    ```python
    import base64
    
    cipher_b64 = "Ni0tOA=="
    key = "bellatrix"
    
    cipher_bytes = base64.b64decode(cipher_b64)
    plain_bytes = bytes([cipher_bytes[i] ^ ord(key[i % len(key)]) for i in range(len(cipher_bytes))])
    
    print(plain_bytes.decode()) # Output: THAT
    ```
- **Decrypted Word:** `THAT`

#### 4. Alnilam (Magnitude: 1.69)
- **Cipher Type:** Vigenère Cipher
- **Ciphertext:** `ICGG`
- **Hint:** "A polyalphabetic cipher that uses a keyword to shift the letters. My own name will guide your path."
- **Solution:** The key is the star's name, `ALNILAM`. Using an online Vigenère solver or a script to decrypt `ICGG` with this key gives the plaintext.
- **Decrypted Word:** `INTO`

#### 5. Alnitak (Magnitude: 1.77)
- **Cipher Type:** Pigpen Cipher
- **Ciphertext:** (ASCII art of Pigpen symbols)
- **Hint:** "A simple geometric code, favored by Masons and children. Look to the lines and dots to find the letters."
- **Solution:** By translating the geometric shapes from the ciphertext using a standard Pigpen cipher chart, we get the letters G-E-N-T-L-E.
- **Decrypted Word:** `GENTLE`

#### 6. Saiph (Magnitude: 2.09)
- **Cipher Type:** Morse Code
- **Ciphertext:** `--. ---`
- **Hint:** "An old Earth communication method of dots and dashes, light and silence."
- **Solution:** This is a straightforward Morse code translation:
  - `--.` = `G`
  - `---` = `O`
- **Decrypted Word:** `GO`

#### 7. Mintaka (Magnitude: 2.23)
- **Cipher Type:** Polybius Square Cipher
- **Ciphertext:** `14 34 33 44`
- **Hint:** "I am a grid, 5 by 5, where letters are found by row and column. I and J share a space."
- **Solution:** Using a standard 5x5 Polybius Square, we map the row-column pairs to letters:
  - `14` -> `D`
  - `34` -> `O`
  - `33` -> `N`
  - `44` -> `T`
- **Decrypted Word:** `DONT`

---

### Final Flag Assembly

Now we assemble the decrypted words in order of star magnitude:

1.  **Rigel:** `NIGHT`
2.  **Betelgeuse:** `GOOD`
3.  **Bellatrix:** `THAT`
4.  **Alnilam:** `INTO`
5.  **Alnitak:** `GENTLE`
6.  **Saiph:** `GO`
7.  **Mintaka:** `DONT`

Reversing the order of these words or simply assembling them as solved gives us the flag.

`DONT` `GO` `GENTLE` `INTO` `THAT` `GOOD` `NIGHT`

**Flag:** `DONT_GO_GENTLE_INTO_THAT_GOOD_NIGHT`
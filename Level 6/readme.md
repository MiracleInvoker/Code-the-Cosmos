# Challenge 6: The Master 01001011 01000101 01011001

### Description
This is the final door that locks your way into the master control of the satellite, Get into the shell, throw in the numbers, speak machine and Code The Cosmos.

### Connection Info
- **Port:** `7000`
- **Connect using Netcat:** `nc <IP_ADDRESS> 7000`

## Solution

This final challenge is a series of seven "gates," each presenting a puzzle that must be solved using bitwise logic. The language of the cosmos, as the intro suggests, is binary. Each prompt poetically describes a common bitwise operation. After solving the first six gates, the seventh requires combining all previous answers to forge the final key.

---

### The Seven Gates

#### Gate 1: The Polarity Gate
- **Prompt:** "The first gate presents a 16-bit stellar map, encoded as 0xB6C3. To pass, you must invert its polarity... Present the resulting map as a 4-digit hexadecimal value."
- **Operation:** "Inverting polarity" means flipping every bit. This is a bitwise **NOT** operation on a 16-bit number. In practice, this is equivalent to XORing the number with a 16-bit mask of all ones (`0xFFFF`).
- **Calculation:** `0xB6C3 ^ 0xFFFF`
  ```
    1011 0110 1100 0011  (0xB6C3)
  ^ 1111 1111 1111 1111  (0xFFFF)
  = 0100 1001 0011 1100  (0x493C)
  ```
- **Answer:** `493C`

#### Gate 2: The Echo Gate
- **Prompt:** "Two cosmic echoes are received from the dawn of time: 0xDEAD and 0xBEEF... Find the pattern of their interference—the true symmetric difference between them."
- **Operation:** "Symmetric difference" is the definition of the bitwise **XOR** operation. It finds where the bits differ.
- **Calculation:** `0xDEAD ^ 0xBEEF`
  ```
    1101 1110 1010 1101  (0xDEAD)
  ^ 1011 1110 1110 1111  (0xBEEF)
  = 0110 0000 0100 0010  (0x6042)
  ```
- **Answer:** `6042`

#### Gate 3: The Nebula Gate
- **Prompt:** "Before you lies a celestial nebula, its form described by the hexadecimal code 0xF0F0... state precisely how many stars burn brightly within this formation."
- **Operation:** "Stars that burn brightly" is a metaphor for set bits (bits with a value of 1). This requires counting the set bits, an operation also known as "popcount" or finding the "Hamming weight."
- **Calculation:** Count the `1`s in the binary representation of `0xF0F0`.
  ```
  0xF0F0 = 1111 0000 1111 0000
  ```
  There are a total of `4 + 0 + 4 + 0 = 8` set bits.
- **Answer:** `8`

#### Gate 4: The Void Shift Gate
- **Prompt:** "You must propel a critical signal, 0x1337, through the void. The journey will amplify its essence eightfold."
- **Operation:** To "amplify eightfold" means to multiply by 8. In binary, multiplying by a power of two is done with a **left bit shift (`<<`)**. Since 8 is 2³, we need to shift left by 3 bits.
- **Calculation:** `0x1337 << 3`
  ```
  0001 0011 0011 0111  (0x1337)
  Shift left 3 positions:
  1001 1001 1011 1000  (0x99B8)
  ```
- **Answer:** `99B8`

#### Gate 5: The Celestial Filter Gate
- **Prompt:** "A raw data stream... reads 0xABCD. You must view it through the Celestial Filter, which has a pattern of 0x0F0F. Only the light that passes through both will reveal the path."
- **Operation:** The concept of a "filter" where a signal only passes if both the source and filter are "on" describes a bitwise **AND** operation. This is also known as masking.
- **Calculation:** `0xABCD & 0x0F0F`
  ```
    1010 1011 1100 1101  (0xABCD)
  & 0000 1111 0000 1111  (0x0F0F)
  = 0000 1011 0000 1101  (0x0B0D)
  ```
- **Answer:** `0B0D`

#### Gate 6: The Galactic Rotation Gate
- **Prompt:** "The lock on this gate is a galactic core, represented by 0xABCD. To unlock it, you must perform a full rotation, moving its northern quadrant to the west... A 4-bit journey across the sky."
- **Operation:** This describes a **circular left shift (rotate left)** by 4 bits (a "quadrant" or nibble). The most significant 4 bits wrap around to become the least significant.
- **Calculation:** Rotate `0xABCD` left by 4 bits.
  ```
  Start:    A B C D
  Rotate:   B C D A
  ```
- **Answer:** `BCDA`

#### Gate 7: THE Lock
- **Prompt:** "The six keys you have forged must now become one... merge the energies of all six of your previous hexadecimal solutions into a single, final key. Combine them all to achieve ignition."
- **Operation:** "Merge the energies" and "final symmetric difference" points to a final chained **XOR** of all previous six answers.
- **Calculation:**
  `0x493C ^ 0x6042 ^ 0x8 ^ 0x99B8 ^ 0x0B0D ^ 0xBCDA`
- **Answer:** `EDA7`

---

### Final Flag Assembly

After successfully solving all seven gates in order, the server grants access and reveals the final flag.

**Flag:** `TH3_UN1V3R5E_15_WR1TT3N_1N_B1N4RY`
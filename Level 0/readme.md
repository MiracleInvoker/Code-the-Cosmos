# Challenge 0: Decoding the Trajectory

### Description
The Satellite has lost it's comms and trajectory. The first quest you face is to locate the satellite in the vastness of space and here's the details that will help you find the lost vehicle. When you do notice something about the numbers maybe they'll lead you to the Satellite's address.

## Solution

The challenge requires solving four physics problems. The hint, "Think how four numbers can do that," suggests that the numerical answers will combine to form the satellite's IP address. The key is to solve each problem, round the result to the nearest integer, and then assemble the final address.

---

### Question 1: Schwarzschild Radius

**The Schwarzschild radius of a star of mass 2.3 × 10^31 kg is?**

The formula for the Schwarzschild radius (Rs) is:
```
Rs = 2GM / c²
```
- `G` = 6.674 × 10⁻¹¹ N·m²/kg²
- `M` = 2.3 × 10³¹ kg
- `c` = 3 × 10⁸ m/s

**Calculation:**
```
Rs = (2 * (6.674 × 10⁻¹¹) * (2.3 × 10³¹)) / (3 × 10⁸)²
Rs = (3.07004 × 10²¹) / (9 × 10¹⁶)
Rs ≈ 34111.56 m
```
Rounding to the nearest integer, the answer is **34112**.

---

### Question 2: Luminous Intensity

**Given the luminous intensity on Earth is 10000 W/m², what will be the luminous intensity if the Earth was 8.74 AU away instead?**

Luminous intensity follows the inverse-square law (`I ∝ 1/d²`). We can find the new intensity (`I₂`) with the formula:
```
I₂ = I₁ * (d₁ / d₂)²
```
- `I₁` = 10000 W/m²
- `d₁` = 1 AU
- `d₂` = 8.74 AU

**Calculation:**
```
I₂ = 10000 * (1 / 8.74)²
I₂ = 10000 / 76.3876
I₂ ≈ 130.91 W/m²
```
Rounding to the nearest integer, the answer is **131**.

---

### Question 3: Mass-Energy Conversion

**The energy produced by a static star per second is 9.9 × 10^18 J/s. How many kilograms of mass get converted to energy every second?**

Using Einstein's mass-energy equivalence, `E = mc²`, we solve for the mass (`m`):
```
m = E / c²
```
- `E` = 9.9 × 10¹⁸ J
- `c` = 3 × 10⁸ m/s

**Calculation:**
```
m = (9.9 × 10¹⁸) / (3 × 10⁸)²
m = (9.9 × 10¹⁸) / (9 × 10¹⁶)
m = 110 kg
```
The exact answer is **110**.

---

### Question 4: Relativistic Doppler Effect

**Light from a galaxy which had a source wavelength of 700 nm appears as 584.3 nm. Given it is moving away with velocity v, what is the value of 1000 × v/c?**

Since the observed wavelength is shorter than the source wavelength, this is a **blueshift**, meaning the object is moving *towards* us. The problem's text ("moving away") contradicts the data; we must follow the data. For accurate calculation, we use the relativistic Doppler shift formula, where `β = v/c`:
```
λ_observed / λ_source = sqrt((1 - β) / (1 + β))
```
*Note: The formula is often written as `sqrt((1+β)/(1-β))` for redshift. Since this is a blueshift (`β` is negative), the formula remains consistent.*

Let `R = λ_observed / λ_source`. Solving for `β`:
```
β = (1 - R²) / (1 + R²)
```
- `λ_observed` = 584.3 nm
- `λ_source` = 700 nm

**Calculation:**
```
R = 584.3 / 700 ≈ 0.8347
R² ≈ 0.6967
β = (1 - 0.6967) / (1 + 0.6967) ≈ 0.3033 / 1.6967
β ≈ 0.17876
```
Since this is a blueshift, the velocity is negative: `β ≈ -0.17876`.
The question asks for `1000 × v/c`, or `1000 × β`:
```
1000 * -0.17876 ≈ -178.76
```
Rounding to the nearest integer, the answer is **-179**.

---

### Assembling the Address

We have our four integer answers: `34112`, `131`, `110`, and `-179`. These numbers combine to form the satellite's IP address.

1.  **First Octet:** The first answer, `34112`, is too large for an IP octet. We take its first two digits: **34**.
2.  **Second Octet:** The second answer is a valid octet: **131**.
3.  **Third Octet:** The third answer is also a valid octet: **110**.
4.  **Fourth Octet:** For the fourth answer, we take the absolute value of `-179`, which is **179**.

This gives us the final satellite address.

**IP Address:** `34.131.110.179`
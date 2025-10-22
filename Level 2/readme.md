# Challenge 2: Camera's Cryptogram

### Description
While Drifting into the depths of the heavens, the camera's modules captured a magnificent image. What define the Pillars of Creation for the eyes might overlay something readable to the mind. When you find it You'll Know where to go next.

- **[Challenge File](./level2.png)**

## Solution

The challenge title, "Camera's Cryptogram," and the description point directly to image steganography - the practice of hiding a message within a file. The goal is to analyze the provided image of the Pillars of Creation to find the hidden data.

### Method: Bit Plane Slicing

A common technique in LSB (Least Significant Bit) steganography is to hide data in the individual bit planes of an image's color channels (Red, Green, and Blue). Each pixel's color value is typically represented by 8 bits (0-7). By isolating and viewing a single bit plane across all pixels, hidden patterns or messages can be revealed.

The intended tool for this challenge is **StegOnline**, a powerful web-based steganography analyzer.

### Step-by-Step Guide

1.  **Navigate to the Tool:** Open your web browser and go to StegOnline:
    > `https://stegonline.georgeom.net/`

2.  **Upload the Image:** Upload the `level2.png` file to the website.

3.  **Browse Bit Planes:** Once the image is loaded, click on the **"Browse Bit Planes"** option. This will generate previews of all 24 bit planes (8 for Red, 8 for Green, 8 for Blue).

4.  **Locate the Flag:** The challenge requires you to inspect these planes for any readable information. By systematically checking them, you will find a clear message hidden in one specific plane.

The flag is located in the **Green channel, bit plane 2**.

When you view this specific plane, the hidden text becomes clearly visible against the background noise.

### The Flag

The text hidden in the Green 2 bit plane is:

`DOPPLER_AND_FOURIER_CHANGE_MY_SIGNALS`
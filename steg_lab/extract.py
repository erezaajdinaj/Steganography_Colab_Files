from PIL import Image
import random

key = 2026         
colour_plane = 1    
bit_position = 7   

stego_image = 'steg_lab/stego-image.bmp'

image = Image.open(stego_image).convert("RGB")
dimensions = image.size
pixels = image.load()

print(f"[INFO] Stego-image: {stego_image}  ({dimensions[0]}x{dimensions[1]})")

total_pixels = dimensions[0] * dimensions[1]

shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)

extractedBits = []

for i in shuffledIndices:
    x = i % dimensions[0]
    y = i // dimensions[0]
    p = format(pixels[x, y][colour_plane], 'b').zfill(8)
    extractedBits.append(p[bit_position])

extractedLengthBits = extractedBits[:14]
extractedLength = int(''.join(extractedLengthBits), 2)

print(f"[INFO] Extracted message length: {extractedLength} characters")

extractedSecretASCII = []

for i in range(extractedLength):
    a = 0
    for j in range(7):
        a += int(extractedBits[14 + i * 7 + j]) * (2 ** (6 - j))
    extractedSecretASCII.append(chr(a))

secret = ''.join(extractedSecretASCII)

print("\n[SUCCESS] Recovered secret message:")
print("=" * 60)
print(secret)
print("=" * 60)
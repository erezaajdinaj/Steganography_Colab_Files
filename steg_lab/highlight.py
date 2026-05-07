from PIL import Image
import random

key = 2026
colour_plane = 1   
bit_position = 7   

cover_image = 'steg_lab/img/flowers.bmp'
output_image = 'steg_lab/highlighted-image.bmp'

num_bits = 623

image = Image.open(cover_image).convert("RGB")
dimensions = image.size
pixels = image.load()
total_pixels = dimensions[0] * dimensions[1]

print(f"[INFO] Cover image: {dimensions[0]}x{dimensions[1]} = {total_pixels} pixels")

shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)

highlight_color = (255, 0, 0)   
for i in range(num_bits):
    idx = shuffledIndices[i]
    x = idx % dimensions[0]
    y = idx // dimensions[0]
    pixels[x, y] = highlight_color

image.save(output_image)
print(f"[SUCCESS] Highlighted image saved as: {output_image}")
print(f"[INFO]    {num_bits} pixels marked in red out of {total_pixels} total pixels")
print(f"[INFO]    That is {100*num_bits/total_pixels:.2f}% of all pixels")
print()
print("[ANALYSIS]")
print("  - Pikselat e zgjedhur duken te shperndare rastesisht (uniformly distributed)")
print("    sepse algoritmi perdor random.shuffle() me seed te caktuar.")
print("  - Metoda NUK do te mbijetonte prerjen (cropping) sepse koordinatat")
print("    e pikselave ndryshojne kur imazhi prehet, dhe renditja e shuffluar")
print("    nuk do te perputhet me te re.")
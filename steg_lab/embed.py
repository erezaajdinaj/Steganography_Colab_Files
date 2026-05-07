from PIL import Image
import random

key = 2026          
colour_plane = 1    
bit_position = 7    

cover_image = 'steg_lab/img/flowers.bmp'
secret_file = 'steg_lab/secret.txt'
output_image = 'steg_lab/stego-image.bmp'

image = Image.open(cover_image).convert("RGB")

dimensions = image.size          

pixels = image.load()

with open(secret_file, "r", encoding="utf-8") as f:
    secret = f.read().strip()

print(f"[INFO] Cover image: {cover_image}  ({dimensions[0]}x{dimensions[1]})")
print(f"[INFO] Secret message ({len(secret)} chars): {secret[:60]}...")

total_pixels = dimensions[0] * dimensions[1]

sbits = ''.join(format(ord(char), 'b').zfill(7) for char in secret)

lbits = format(len(secret), 'b').zfill(14)

bits = lbits + sbits

print(f"[INFO] Total pixels: {total_pixels}")
print(f"[INFO] Bits needed:  {len(bits)}")

if len(bits) > total_pixels:
    raise ValueError(
        f"Imazhi nuk ka kapacitet te mjaftueshem! "
        f"Nevojiten {len(bits)} bite, por disponohen vetem {total_pixels}."
    )

print(f"[INFO] Capacity check passed. Using {len(bits)}/{total_pixels} pixels.")

shuffledIndices = list(range(total_pixels))
random.seed(key)
random.shuffle(shuffledIndices)

def modify_pixel(pixel, plane, bit, modifier):
    """
    Modifikon nje kanal ngjyre te nje pikseli.
    modifier: +1 per te vendosur bitin ne 1, -1 per ne 0
    """
    m = modifier * (2 ** (7 - bit))
    r = pixel[0] + m if plane == 0 else pixel[0]
    g = pixel[1] + m if plane == 1 else pixel[1]
    b = pixel[2] + m if plane == 2 else pixel[2]
    return (r, g, b)

for i in range(len(bits)):
    x = shuffledIndices[i] % dimensions[0]
    y = shuffledIndices[i] // dimensions[0]

    p = format(pixels[x, y][colour_plane], 'b').zfill(8)

    if p[bit_position] == '0' and bits[i] == '1':
        pixels[x, y] = modify_pixel(pixels[x, y], colour_plane, bit_position, 1)
    elif p[bit_position] == '1' and bits[i] == '0':
        pixels[x, y] = modify_pixel(pixels[x, y], colour_plane, bit_position, -1)

image.save(output_image)
print(f"\n[SUCCESS] Embedding complete! Stego-image saved as: {output_image}")
print(f"[INFO]    {len(bits)} bits embedded ({len(secret)} characters + 14-bit header)")
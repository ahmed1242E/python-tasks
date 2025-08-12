from PIL import Image

# Load image
image = Image.open("input.jpg")  # Change to your image path

# Get dimensions
width, height = image.size

# Create black pixels in left quarter
pixels = image.load()
for x in range(width // 4):  # left quarter width
    for y in range(height):
        pixels[x, y] = (0, 0, 0)  # RGB black

# Save modified image
image.save("output.jpg")
print("Image saved as output.jpg")
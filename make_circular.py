from PIL import Image, ImageDraw

# Open the original image
img = Image.open('public/sequence/s1/prakash.jpeg')

# Get the smaller dimension to crop a square
size = min(img.width, img.height)

# Crop to square from center
left = (img.width - size) // 2
top = (img.height - size) // 2
img_square = img.crop((left, top, left + size, top + size))

# Create circular mask
mask = Image.new('L', (size, size), 0)
draw = ImageDraw.Draw(mask)
draw.ellipse([0, 0, size, size], fill=255)

# Apply mask to create circular image
circular_img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
img_square_rgba = img_square.convert('RGBA')
circular_img.paste(img_square_rgba, (0, 0), mask)

# Save as PNG
circular_img.save('public/sequence/s1/prakash-circle.png')
print('✓ Circular image created: prakash-circle.png')

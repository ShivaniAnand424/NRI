from PIL import Image

src = Image.open("static/images/nripmc-logo.jpg").convert("RGBA")

# Fit the whole logo inside a square (nothing gets cropped)
size = max(src.size)
canvas = Image.new("RGBA", (size, size), (255, 255, 255, 255))
canvas.paste(src, ((size - src.width) // 2, (size - src.height) // 2))

canvas.resize((512, 512), Image.LANCZOS).save("static/images/favicon.png")
print("Created static/images/favicon.png")
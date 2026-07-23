import os
from PIL import Image, ImageDraw

def generate_multi_size_ico():
    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (24, 24), (16, 16)]
    images = []

    for w, h in sizes:
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        margin = max(1, int(w * 0.06))
        radius = max(2, int(w * 0.18))

        # Outer glass container
        draw.rounded_rectangle(
            [margin, margin, w - margin, h - margin],
            radius=radius,
            fill=(18, 14, 34, 230),
            outline=(0, 242, 254, 200),
            width=max(1, int(w * 0.015))
        )

        # Bar 1 (Cyan)
        b1_top = int(h * 0.23)
        b1_bot = int(h * 0.35)
        b1_fill = int(w * 0.65)
        draw.rounded_rectangle([int(w * 0.16), b1_top, int(w * 0.84), b1_bot], radius=max(1, int(w * 0.05)), fill=(255, 255, 255, 30))
        draw.rounded_rectangle([int(w * 0.16), b1_top, b1_fill, b1_bot], radius=max(1, int(w * 0.05)), fill=(0, 242, 254, 255))

        # Bar 2 (Pink)
        b2_top = int(h * 0.44)
        b2_bot = int(h * 0.56)
        b2_fill = int(w * 0.75)
        draw.rounded_rectangle([int(w * 0.16), b2_top, int(w * 0.84), b2_bot], radius=max(1, int(w * 0.05)), fill=(255, 255, 255, 30))
        draw.rounded_rectangle([int(w * 0.16), b2_top, b2_fill, b2_bot], radius=max(1, int(w * 0.05)), fill=(241, 7, 163, 255))

        # Bar 3 (Gold)
        b3_top = int(h * 0.65)
        b3_bot = int(h * 0.77)
        b3_fill = int(w * 0.55)
        draw.rounded_rectangle([int(w * 0.16), b3_top, int(w * 0.84), b3_bot], radius=max(1, int(w * 0.05)), fill=(255, 255, 255, 30))
        draw.rounded_rectangle([int(w * 0.16), b3_top, b3_fill, b3_bot], radius=max(1, int(w * 0.05)), fill=(246, 211, 101, 255))

        images.append(img)

    icon_path = "app_icon.ico"
    images[0].save(
        icon_path,
        format="ICO",
        sizes=[(img.width, img.height) for img in images],
        append_images=images[1:]
    )
    print(f"Generated multi-size Windows icon: {icon_path}")

if __name__ == "__main__":
    generate_multi_size_ico()

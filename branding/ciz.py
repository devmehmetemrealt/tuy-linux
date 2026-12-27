# Tüy Linux'un özgün duvar kâğıtları ve logosu (python3-pil)
import math, sys
from PIL import Image, ImageDraw

out = sys.argv[1]

def feather(size, color, spine):
    w = size
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    def point(t):  # tüyün gövdesi: hafif kıvrık çizgi
        return (w*(0.18 + 0.66*t), w*(0.86 - 0.72*t - 0.10*math.sin(math.pi*t)))
    for i in range(46):
        t = 0.14 + 0.84*i/46
        x, y = point(t)
        length = w*0.23*math.sin(math.pi*(i + 2)/50)**0.7
        for angle in (-95, 8):
            a = math.radians(angle)
            end = (x + length*math.cos(a), y + length*math.sin(a))
            d.line([(x, y), end], fill=color, width=max(2, w//105))
    d.line([point(i/60) for i in range(61)], fill=spine, width=max(3, w//90), joint="curve")
    return im

for name, top, bottom, tint in (("gece", (18, 24, 38), (38, 62, 84), (190, 225, 255)),
                                ("safak", (58, 42, 82), (232, 140, 112), (255, 236, 220)),
                                ("orman", (12, 40, 38), (64, 112, 84), (214, 244, 214))):
    W, H = 1920, 1080
    grad = Image.linear_gradient("L").resize((W, H))
    bg = Image.composite(Image.new("RGB", (W, H), bottom), Image.new("RGB", (W, H), top), grad).convert("RGBA")
    big = feather(1600, tint + (255,), (255, 255, 255, 255)).resize((800, 800), Image.LANCZOS)
    big.putalpha(big.getchannel("A").point(lambda a: a*55//100))
    bg.alpha_composite(big, (1000, 150))
    bg.convert("RGB").save(f"{out}/{name}.png", optimize=True)

feather(1024, (150, 205, 245, 255), (255, 255, 255, 255)).resize((256, 256), Image.LANCZOS).save(f"{out}/tuy-logo.png")

# ---- açılış görselleri ----
from PIL import ImageFont

def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)

logo = Image.open(f"{out}/tuy-logo.png")
logo.save(f"{out}/plymouth-logo.png")
dot = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
ImageDraw.Draw(dot).ellipse((0, 0, 47, 47), fill=(108, 184, 246, 255))
dot.resize((12, 12), Image.LANCZOS).save(f"{out}/plymouth-nokta.png")

grad = Image.linear_gradient("L").resize((640, 480))
splash = Image.composite(Image.new("RGB", (640, 480), (38, 62, 84)), Image.new("RGB", (640, 480), (18, 24, 38)), grad).convert("RGBA")
splash.alpha_composite(logo.resize((110, 110), Image.LANCZOS), (265, 30))
ImageDraw.Draw(splash).text((320, 170), "Tüy Linux", font=font(34), fill="white", anchor="mm")
splash.convert("RGB").save(f"{out}/acilis.png")

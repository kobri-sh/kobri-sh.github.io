"""Makes images/ from the pictures in the app's repositories, checked out beside
this one. Run `make guide-shots` in kobrish first: it renders them from a demo.

    python3 _build/pictures.py
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS = os.path.dirname(HERE)
PICTURES = {  # name on the website: source, width
    "desktop": ("kobrish/docs/screenshots/desktop-%s.png", 1440),
    "home": ("kobrish/docs/guide/%s-05-home.png", 1280),
    "terminal": ("kobrish/docs/guide/%s-10-terminal.png", 1280),
    "phone-files": ("kobrish-mobile/docs/screenshots/files-%s.png", 600),
    "phone-terminal": ("kobrish-mobile/docs/screenshots/terminal-%s.png", 600),
}

for lang, folder in (("en", "images"), ("ar", "images/ar")):
    for name, (src, width) in PICTURES.items():
        im = Image.open(os.path.join(APPS, src % lang)).convert("RGB")
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(os.path.join(HERE, folder, name + ".jpg"), quality=85, optimize=True, progressive=True)
        print("%s/%s.jpg %dx%d" % (folder, name, im.width, im.height))

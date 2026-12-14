from PIL import Image, ImageOps

from datetime import datetime
from zoneinfo import ZoneInfo

import modules.generator as module


input_folder = "input"
output_folder = "output"

duck = Image.open(f"{input_folder}/kalle-anka.png")

# Steg 1: Gör svartvit
bw_duck = duck.convert("L")

# Steg 2: Klipp av 100 pixlar på vardera sida
bw_duck = ImageOps.crop(bw_duck, (100, 0, 100, 0))

# Steg 3: Skapa en vit border
bw_duck = ImageOps.expand(bw_duck, 10, (255))

now = datetime.now()
# PowerShell "ff" is the first two digits of the fractional seconds (hundredths)
centiseconds = now.microsecond // 10000
filename = f"{module.string_id(8)}_{now:%d}.{now:%m}.{now:%Y}"
print(f"Output filename: {filename}")

# Steg 4: Spara bilden
bw_duck.save(f"{output_folder}/{filename}.png")

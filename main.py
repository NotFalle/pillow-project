from PIL import Image, ImageEnhance
from datetime import datetime
from zoneinfo import ZoneInfo

time_zone = datetime.now(ZoneInfo("Europe/Stockholm"))
print(time_zone)

input_folder = "input"
output_folder = "output"

duck = Image.open(f"{input_folder}/kalle-anka.png")

# Steg 1: Gör svartvit
bw_duck = duck.convert("L")

now = datetime.now()
# PowerShell "ff" is the first two digits of the fractional seconds (hundredths)
centiseconds = now.microsecond // 10000
filename = f"output_{now:%d}.{now:%m}.{now:%Y}_{now:%H}:{now:%M}_{now:%S}.{centiseconds:04d}s"
print(f"Output filename: {filename}")

# Steg 4: Spara bilden
bw_duck.save(f"{output_folder}/{filename}.png")
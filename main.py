import sys
import subprocess
import importlib.util


def check_packages(required):
    missing = []

    for module, package in required.items():
        if importlib.util.find_spec(module) is None:
            missing.append(package)

    return missing


def install_packages(packages):
    if packages:
        subprocess.check_call([
            sys.executable,
            "-m",
            "pip",
            "install",
            *packages
        ])

def yon(message):
    while True:
        user_input = input(f"{message} [y/n]: ").lower().strip()
        if user_input in ("y", "n"):
            return user_input
        print("y/n - Yes or no, try again.")


def main():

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
    filename = f"output_{now:%d}.{now:%m}.{now:%Y}_{now:%H}.{now:%M}_{now:%S}.{centiseconds:04d}s"
    print(f"Output filename: {filename}")

    # Steg 4: Spara bilden
    bw_duck.save(f"{output_folder}/{filename}.png")



if __name__ == "__main__":
    required = {
        "PIL": "Pillow"
    }

    print("Checking packages.")
    missing = check_packages(required)

    if missing:
        print(f"Följande paket saknas!")
        print(missing)
        if yon("Vill du installera dessa paket?") == "y":
            try:
                print("Installerar paket...")
                install_packages(missing)
            except subprocess.CalledProcessError:
                print("Installationen misslyckades!")
                sys.exit(1)

            importlib.invalidate_caches()

            if check_packages(required):
                print("Nödvändiga paket kunde inte hittas.")
                sys.exit(1)

            print("Installationen lyckades!")
        else:
            print("Programmet avslutas.")
            sys.exit(1)

    print("Execution complete.")
    main()
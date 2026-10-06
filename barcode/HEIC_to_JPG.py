from pathlib import Path
from pillow_heif import register_heif_opener
from PIL import Image


if __name__ == "__main__":
    register_heif_opener()

    # Folder containing your HEIC files
    input_folder = Path("/Users/nealsmalley/Desktop/Productivity/barcode/HEIC")

    # Folder where you want the JPGs saved
    output_folder = Path("/Users/nealsmalley/Desktop/Productivity/barcode/JPG")
    output_folder.mkdir(exist_ok=True)  # Create it if it doesn't exist

    for heic_file in input_folder.glob("*.HEIC"):
        jpg_file = output_folder / f"{heic_file.stem}.jpg"

        with Image.open(heic_file) as img:
            if img.mode != "RGB":
                img = img.convert("RGB")
            img.save(jpg_file, "JPEG", quality=95)

        print(f"Converted {heic_file.name} -> {jpg_file}")
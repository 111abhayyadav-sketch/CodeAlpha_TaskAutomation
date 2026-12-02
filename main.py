
from pathlib import Path
import shutil

# Project folder location
BASE_DIR = Path(__file__).resolve().parent

# Source and destination folders
SOURCE_FOLDER = BASE_DIR / "source_images"
DESTINATION_FOLDER = BASE_DIR / "organized_images"


def organize_images():

    # Create folders if they do not exist
    SOURCE_FOLDER.mkdir(exist_ok=True)
    DESTINATION_FOLDER.mkdir(exist_ok=True)

    # Find PNG, JPG and JPEG images
    image_files = [
        file for file in SOURCE_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in [".png", ".jpg", ".jpeg"]
    ]

    if not image_files:
        print("No image files found!")
        return

    moved_count = 0

    # Move images to destination folder
    for file in image_files:

        destination = DESTINATION_FOLDER / file.name
        counter = 1

        # Avoid overwriting files
        while destination.exists():
            destination = DESTINATION_FOLDER / (
                f"{file.stem}_{counter}{file.suffix}"
            )
            counter += 1

        shutil.move(str(file), str(destination))

        print(f"Moved: {file.name}")
        moved_count += 1

    print("\nAutomation Completed Successfully!")
    print("Total Images Moved:", moved_count)


if __name__ == "__main__":
    organize_images()

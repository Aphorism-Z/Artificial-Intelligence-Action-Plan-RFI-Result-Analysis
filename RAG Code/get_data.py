from pathlib import Path
import shutil

# Define source and destination directories
raw_data_dir = Path(__file__).parent / "raw_data"
full_data_dir = Path(__file__).parent / "full_data"

# Create the destination directory if it doesn't exist
full_data_dir.mkdir(exist_ok=True)

# Traverse through each category folder
for category_dir in raw_data_dir.iterdir():
    if not category_dir.is_dir():
        continue  # Skip non-folders

    category_name = category_dir.name
    category_output_dir = full_data_dir / category_name
    category_output_dir.mkdir(parents=True, exist_ok=True)

    # Traverse each document folder inside the category
    for doc_dir in category_dir.iterdir():
        if not doc_dir.is_dir():
            continue

        # Locate full.md file
        full_md_file = doc_dir / "full.md"
        if not full_md_file.exists():
            print(f"Warning: {full_md_file} not found.")
            continue

        # Remove ".pdf" and what follows in the folder name, if present
        folder_name = doc_dir.name
        base_name = folder_name.split(".pdf")[0] if ".pdf" in folder_name else folder_name

        # Construct destination file name and path
        output_name = base_name + ".txt"
        output_path = category_output_dir / output_name

        # Copy and rename full.md to full_data/
        shutil.copy(full_md_file, output_path)

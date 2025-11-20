from pathlib import Path
import json

# Initialize the result dictionary
datalist = {}

# Path to the full_data folder
data_dir = Path(__file__).parent / "full_data"

# Iterate through each category folder
for category_dir in data_dir.iterdir():
    if category_dir.is_dir():
        category_name = category_dir.name
        datalist[category_name] = []

        # List all .txt files in this category folder
        for file in category_dir.glob("*.txt"):
            datalist[category_name].append(file.name)

# Save to JSON file
output_path = Path(__file__).parent / "full_datalist.json"
with output_path.open("w", encoding="utf-8") as f:
    json.dump(datalist, f, indent=4, ensure_ascii=False)

print("Document names saved to:", output_path)

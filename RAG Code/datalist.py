from pathlib import Path
import json  


datalist = {}
# Path to your file
data_dir = Path(__file__).parent / "data"

for category in data_dir.iterdir():
    if category.is_dir():
        datalist[category.name] = []
        csv_file = category.name + ".csv"
        file = category / csv_file

        with file.open(encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split('\t')
                if len(parts) == 2:
                    formatted = f"{parts[1]}-{parts[0].replace('.pdf', '.txt')}"
                    datalist[category.name].append(formatted)


output_path = Path(__file__).parent / "datalist.json"

with output_path.open('w', encoding='utf-8') as f:
    json.dump(datalist, f, indent=4, ensure_ascii=False)

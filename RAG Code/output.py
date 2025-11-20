import json
from pathlib import Path

# Load files
base_dir = Path(__file__).parent
llm_path = base_dir / "output" / "llm_tags.json"
datalist_path = base_dir / "full_datalist.json"

with open(llm_path, "r", encoding="utf-8") as f:
    llm = json.load(f)

with open(datalist_path, "r", encoding="utf-8") as f:
    full_datalist = json.load(f)

# Build document-to-section mapping
doc_to_section = {
    doc: section
    for section, docs in full_datalist.items()
    for doc in docs
}

# Final nested output structure
output = {}

for doc_name, lines in llm.items():
    section = doc_to_section.get(doc_name)
    if not section:
        print(f"⚠️ Skipping {doc_name} — not found in full_datalist.json")
        continue

    current_category = None
    explanation = None
    action = None

    for line in lines:
        if "**Category:" in line:
            # Store previous block before moving on
            if current_category and explanation and action:
                output.setdefault(current_category, {}).setdefault(section, {})[doc_name] = [explanation, action]

            # Start a new block
            current_category = line.split("**Category:")[1].split("**")[0].strip()
            explanation = None
            action = None

        elif "**Explanation:**" in line:
            explanation = line.strip()

        elif "**Proposed Action:**" in line:
            action = line.strip()

    # Save the last block
    if current_category and explanation and action:
        output.setdefault(current_category, {}).setdefault(section, {})[doc_name] = [explanation, action]

# Save the result
output_path = base_dir / "structured_output.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(output, f, indent=4)

print("✅ Structured output saved to:", output_path)

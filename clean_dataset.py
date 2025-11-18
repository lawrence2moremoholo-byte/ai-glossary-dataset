import json
from pathlib import Path

print("✅ Script started...")

# Step 1: Load the JSON file
json_path = Path("glossary_output.json")
if not json_path.exists():
    raise FileNotFoundError("❌ glossary_output.json not found in this folder.")

with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Step 2: Extract the nested structure
glossary = data.get("glossary_by_level", {})
cleaned = []
counter = 1

# Step 3: Flatten the data
for level, terms in glossary.items():        # "Basic", "Advanced", etc.
    for key, entry in terms.items():         # "accuracy", "AI", etc.
        if not isinstance(entry, dict):
            continue

        english = entry.get("en", {})
        zulu = entry.get("zu", {})
        xhosa = entry.get("xh", {})
        afrikaans = entry.get("af", {})

        cleaned.append({
            "id": counter,
            "term_key": key,
            "term_english": english.get("term", ""),
            "term_isizulu": zulu.get("term", ""),
            "term_isixhosa": xhosa.get("term", ""),
            "term_afrikaans": afrikaans.get("term", ""),
            "definition": {
                "english": english.get("definition", ""),
                "isizulu": zulu.get("definition", ""),
                "isixhosa": xhosa.get("definition", ""),
                "afrikaans": afrikaans.get("definition", "")
            },
            "category": level,
            "source": entry.get("attribution", {}).get(
                "source_author", "Google Research SSA AI Terminologies"
            )
        })
        counter += 1

# Step 4: Save the cleaned dataset
with open("cleaned_glossary.json", "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2, ensure_ascii=False)

print(f"✅ Extracted {len(cleaned)} glossary entries.")
print("✅ Cleaned dataset saved as cleaned_glossary.json")


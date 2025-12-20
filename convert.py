import csv
import json
import sys

def convert_csv_to_json(csv_path, json_path):
    """
    Converts a CSV file with song rules into a JSON file compatible with the BTW Music Player structure.
    """
    all_rules = []

    condition_keys = [
        "dimension", "biome", "time_of_day", "is_in_combat",
        "weather", "is_in_cave", "boss_type", "victory_after_boss", 
        "is_low_health", "is_menu"
    ]

    try:
        with open(csv_path, mode='r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)

            for row in csv_reader:
                if not any(row.values()):
                    continue

                rule = {
                    "file": row.get("file", ""),
                    "priority": int(row.get("priority", 0)),
                    "conditions": {}
                }

                title_value = row.get("title")
                if title_value and title_value.strip():
                    rule["title"] = title_value.strip()

                for key in condition_keys:
                    value = row.get(key)
                    if value and value.strip():
                        val_lower = value.lower().strip()
                        if val_lower == 'true':
                            rule["conditions"][key] = True
                        elif val_lower == 'false':
                            rule["conditions"][key] = False
                        else:
                            rule["conditions"][key] = value

                all_rules.append(rule)

        with open(json_path, 'w', encoding='utf-8') as json_file:
            json.dump(all_rules, json_file, indent=2, ensure_ascii=False)

        print(f"Successfully converted {csv_path} on {json_path}")
        print(f"Add {len(all_rules)} rules.")

    except FileNotFoundError:
        print(f"ERROR: FILE {csv_path} not found.")
    except ValueError as e:
        print(f"DATA ERROR: Check that the priorities are numbers. Details: {e}")
    except Exception as e:
        print(f"An unexpected error has occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("How to use: python convert.py <input_file.csv> <output_file.json>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    convert_csv_to_json(input_file, output_file)
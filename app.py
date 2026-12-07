import pull_smash_ultimate_stats as stats
import json
from tabulate import tabulate

def main(filename="smash_data.json"):
    while True:
        try:
            with open(filename, "r") as file:
                data = json.load(file)
                break
        except FileNotFoundError:
            stats.build_character_json(filename)

    for key, value in data.items():
        print(f"{key}")
        print(tabulate(value, headers="keys"))

if __name__ == "__main__":
    main()

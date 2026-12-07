import pull_smash_ultimate_stats as stats
import json
from tabulate import tabulate
from itertools import islice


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
        first_six_dict = dict(islice(value.items(), 6))
        print(tabulate(first_six_dict.items(), headers=list(
            first_six_dict.keys()), tablefmt="grid"))


if __name__ == "__main__":
    main()

 
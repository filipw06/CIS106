# Module 13 - Problem 3: Read batting averages from a file
from pathlib import Path


def load_players(filename):
    players = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            name, average = line.strip().split(",")
            players[name] = float(average)
    return players


def print_players(players):
    print(f"{'Player Last Name':<20}{'Batting Average':>16}")
    print("-" * 36)
    for name, average in players.items():
        print(f"{name:<20}{average:>16.3f}")


def main():
    data_file = Path(__file__).with_name("batting_averages.txt")
    players = load_players(data_file)
    print_players(players)


if __name__ == "__main__":
    main()

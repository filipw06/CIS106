# Problem 5 - Search with name not found message
from pathlib import Path

def load_players(filename):
    names = []
    averages = []
    with open(filename, "r") as file:
        for line in file:
            name, average = line.strip().split(",")
            names.append(name)
            averages.append(float(average))
    return names, averages

def display_players(names, averages):
    for index in range(len(names)):
        print(names[index], "-", format(averages[index], ".3f"))

def search_player(names, averages, last_name):
    for index in range(len(names)):
        if names[index].lower() == last_name.lower():
            print(names[index], "-", format(averages[index], ".3f"))
            return
    print("Name not found")

def main():
    filename = Path(__file__).with_name("batting_averages.txt")
    names, averages = load_players(filename)
    print("Players and batting averages:")
    display_players(names, averages)
    while True:
        last_name = input("\nEnter a last name (or quit): ").strip()
        if last_name.lower() == "quit":
            break
        search_player(names, averages, last_name)

if __name__ == "__main__":
    main()

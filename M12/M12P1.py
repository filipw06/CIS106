# Problem 1 - Arrays

def display_names(names):
    for name in names:
        print(name)

def display_reverse(names):
    index = len(names) - 1
    while index >= 0:
        print(names[index])
        index -= 1

def main():
    names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
             "Garcia", "Miller", "Davis", "Wilson", "Taylor"]
    print("Names in original order:")
    display_names(names)
    print("\nNames in reverse order:")
    display_reverse(names)

if __name__ == "__main__":
    main()

# Problem 2 - Parallel arrays

def display_students(names, scores):
    for index in range(len(names)):
        print(names[index], "-", scores[index])

def display_reverse(names, scores):
    index = len(names) - 1
    while index >= 0:
        print(names[index], "-", scores[index])
        index -= 1

def main():
    names = ["Smith", "Johnson", "Williams", "Brown", "Jones",
             "Garcia", "Miller", "Davis", "Wilson", "Taylor"]
    scores = [88, 76, 95, 82, 91, 73, 85, 99, 79, 90]
    print("Students and exam scores:")
    display_students(names, scores)
    print("\nStudents and exam scores in reverse:")
    display_reverse(names, scores)

if __name__ == "__main__":
    main()

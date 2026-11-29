# Problem 3 - Highest and lowest exam scores
from pathlib import Path

def load_students(filename):
    names = []
    scores = []
    with open(filename, "r") as file:
        for line in file:
            name, score = line.strip().split(",")
            names.append(name)
            scores.append(int(score))
    return names, scores

def display_high_low(names, scores):
    high_var = 0
    low_var = 999
    high_index = 0
    low_index = 0
    for index in range(len(scores)):
        if scores[index] > high_var:
            high_var = scores[index]
            high_index = index
        if scores[index] < low_var:
            low_var = scores[index]
            low_index = index
    print("Highest score:", names[high_index], "-", high_var)
    print("Lowest score:", names[low_index], "-", low_var)

def main():
    filename = Path(__file__).with_name("student_scores.txt")
    names, scores = load_students(filename)
    display_high_low(names, scores)

if __name__ == "__main__":
    main()

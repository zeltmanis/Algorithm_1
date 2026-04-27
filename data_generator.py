import json
import random


def generate_name(index):
    letters = ""
    i = index
    while True:
        letters = chr(ord('A') + i % 26) + letters
        i = i // 26 - 1
        if i < 0:
            break
    return "Student" + letters


def generate_departments(count):
    base_names = [
        "Math", "Physics", "Chemistry", "Biology", "History",
        "Literature", "Economics", "Philosophy", "Psychology", "Engineering",
        "Art", "Music", "Law", "Medicine", "Sociology",
        "Linguistics", "Geography", "Astronomy", "Statistics", "Theology"
    ]
    if count <= len(base_names):
        return base_names[:count]
    departments = list(base_names)
    for i in range(count - len(base_names)):
        departments.append(f"Department{i + 21}")
    return departments


def generate_students(num_students, num_departments, min_score=0, max_score=100):
    departments = generate_departments(num_departments)
    students = []
    for i in range(num_students):
        name = generate_name(i)
        department = random.choice(departments)
        score = random.randint(min_score, max_score)
        students.append({"name": name, "department": department, "score": score})
    return students


def main():
    num_students = int(input("How many students to generate? "))
    num_departments = int(input("How many departments? "))

    students = generate_students(num_students, num_departments)

    with open("generated_students.json", "w") as f:
        json.dump(students, f, indent=2)

    print(f"\nGenerated {num_students} students across {num_departments} departments.")
    print("Saved to generated_students.json")
    print("\nSample:")
    for s in students[:5]:
        print(f"  {s['name']} — {s['department']} — {s['score']}")
    if num_students > 5:
        print(f"  ... and {num_students - 5} more")


if __name__ == "__main__":
    main()

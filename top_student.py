import json
import random
import time
import matplotlib.pyplot as plt

TOP_SCORERS_FILE = "top_scorers.json"
ALL_STUDENTS_FILE = "all_students.json"
top_scorers = []
all_students = []


# --- Save / Load ---

def save_data():
    with open(TOP_SCORERS_FILE, "w") as f:
        json.dump(top_scorers, f, indent=2)
    with open(ALL_STUDENTS_FILE, "w") as f:
        json.dump(all_students, f, indent=2)


def load_data():
    global top_scorers, all_students
    try:
        with open(TOP_SCORERS_FILE, "r") as f:
            top_scorers = json.load(f)
    except FileNotFoundError:
        top_scorers = []
    try:
        with open(ALL_STUDENTS_FILE, "r") as f:
            all_students = json.load(f)
    except FileNotFoundError:
        all_students = []


# --- Validation ---

def validate_name(prompt):
    while True:
        value = input(prompt).strip()
        if value and value.replace(" ", "").isalpha():
            return value
        print("Wrong value. Please enter a valid name (letters only).")


def validate_score(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) >= 0:
            return int(value)
        print("Wrong value. Please enter a valid score (positive integer).")


# --- Core Algorithm ---

def add_student(name, department, score):
    for i, record in enumerate(top_scorers):
        if record["department"] == department:
            if score > record["score"]:
                top_scorers.pop(i)
                all_students.append(record)
                top_scorers.append({"name": name, "department": department, "score": score})
            elif score < record["score"]:
                all_students.append({"name": name, "department": department, "score": score})
            else:
                if name.lower() < record["name"].lower():
                    top_scorers.pop(i)
                    all_students.append(record)
                    top_scorers.append({"name": name, "department": department, "score": score})
                else:
                    all_students.append({"name": name, "department": department, "score": score})
            return
    top_scorers.append({"name": name, "department": department, "score": score})


# --- Print ---

def print_top_scorers():
    if not top_scorers:
        print("No records yet.")
        return
    print("\n--- Top Scorers ---")
    for record in top_scorers:
        print(f"{record['department']} — {record['name']} — {record['score']}")
    print()


def print_all_students():
    if not all_students:
        print("No other students yet.")
        return
    print("\n--- All Other Students ---")
    for record in all_students:
        print(f"{record['department']} — {record['name']} — {record['score']}")
    print()


# --- Data Generator ---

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


def generate_students(num_students, num_departments):
    departments = generate_departments(num_departments)
    students = []
    for i in range(num_students):
        name = generate_name(i)
        department = random.choice(departments)
        score = random.randint(0, 100)
        students.append({"name": name, "department": department, "score": score})
    return students


def menu_generate():
    global top_scorers, all_students
    num_students = int(input("How many students to generate? "))
    num_departments = int(input("How many departments? "))
    students = generate_students(num_students, num_departments)

    # Save raw generated data
    with open("generated_students.json", "w") as f:
        json.dump(students, f, indent=2)
    print(f"\nGenerated {num_students} students across {num_departments} departments.")
    print("Saved to generated_students.json")

    # Run through algorithm
    top_scorers = []
    all_students = []
    for s in students:
        add_student(s["name"], s["department"], s["score"])
    save_data()

    print(f"Processed through algorithm:")
    print(f"  Top scorers: {len(top_scorers)} → {TOP_SCORERS_FILE}")
    print(f"  Other students: {len(all_students)} → {ALL_STUDENTS_FILE}")


# --- Benchmark ---

def run_benchmark_at_size(num_students, num_departments):
    students = generate_students(num_students, num_departments)
    bench_top = []
    bench_all = []

    start = time.time()
    for s in students:
        # inline add_student logic for isolated benchmark
        name, department, score = s["name"], s["department"], s["score"]
        found = False
        for i, record in enumerate(bench_top):
            if record["department"] == department:
                found = True
                if score > record["score"]:
                    bench_top.pop(i)
                    bench_all.append(record)
                    bench_top.append({"name": name, "department": department, "score": score})
                elif score < record["score"]:
                    bench_all.append({"name": name, "department": department, "score": score})
                else:
                    if name.lower() < record["name"].lower():
                        bench_top.pop(i)
                        bench_all.append(record)
                        bench_top.append({"name": name, "department": department, "score": score})
                    else:
                        bench_all.append({"name": name, "department": department, "score": score})
                break
        if not found:
            bench_top.append({"name": name, "department": department, "score": score})
    end = time.time()

    return end - start


def menu_benchmark():
    dept_a = int(input("First department count (e.g. 5): "))
    dept_b = int(input("Second department count (e.g. 100): "))
    sizes = [1000, 5000, 10000, 50000, 100000]

    print(f"\n--- Benchmark: {dept_a} departments ---")
    print(f"{'Students':<12} {'Time (sec)':<15}")
    print("-" * 30)
    times_a = []
    for size in sizes:
        elapsed = run_benchmark_at_size(size, dept_a)
        times_a.append(elapsed)
        print(f"{size:<12} {elapsed:<15.6f}")

    print(f"\n--- Benchmark: {dept_b} departments ---")
    print(f"{'Students':<12} {'Time (sec)':<15}")
    print("-" * 30)
    times_b = []
    for size in sizes:
        elapsed = run_benchmark_at_size(size, dept_b)
        times_b.append(elapsed)
        print(f"{size:<12} {elapsed:<15.6f}")

    # Plot graph
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times_a, 'bo-', linewidth=2, markersize=8, label=f"{dept_a} departments")
    plt.plot(sizes, times_b, 'rs-', linewidth=2, markersize=8, label=f"{dept_b} departments")

    # Add reference lines based on larger result
    max_time = max(max(times_a), max(times_b))
    linear_ref = [max_time * (s / max(sizes)) for s in sizes]
    quadratic_ref = [max_time * (s / max(sizes)) ** 2 for s in sizes]

    plt.plot(sizes, linear_ref, 'g--', alpha=0.4, label="O(n) reference")
    plt.plot(sizes, quadratic_ref, 'r--', alpha=0.4, label="O(n²) reference")

    plt.xlabel("Number of Students")
    plt.ylabel("Time (seconds)")
    plt.title(f"Algorithm Time Complexity: {dept_a} vs {dept_b} departments")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("benchmark_graph.png", dpi=150)
    plt.show()
    print("\nGraph saved to benchmark_graph.png")


# --- Main Menu ---

def main():
    load_data()
    while True:
        print("\n=== Student Registry ===")
        print("1. Add student manually")
        print("2. View lists (top scorers / all students)")
        print("3. Generate synthetic data")
        print("4. Run benchmark & show graph")
        print("5. Quit")
        command = input("\nChoose option (1-5): ").strip()

        if command == "1":
            name = validate_name("Enter student name: ")
            department = validate_name("Enter department: ")
            score = validate_score("Enter exam score: ")
            add_student(name, department, score)
            save_data()
            print(f"Added: {name}, {department}, {score}")

        elif command == "2":
            print_top_scorers()
            print_all_students()

        elif command == "3":
            menu_generate()

        elif command == "4":
            menu_benchmark()

        elif command == "5":
            save_data()
            print("Data saved. Goodbye.")
            break

        else:
            print("Unknown option. Try 1-5.")


if __name__ == "__main__":
    main()

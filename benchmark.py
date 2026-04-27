import time
from data_generator import generate_students


def add_student(top_scorers, all_students, name, department, score):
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


def run_benchmark(num_students, num_departments):
    students = generate_students(num_students, num_departments)
    top_scorers = []
    all_students = []

    start = time.time()
    for s in students:
        add_student(top_scorers, all_students, s["name"], s["department"], s["score"])
    end = time.time()

    return end - start


def main():
    num_departments = int(input("How many departments? "))
    sizes = [100, 500, 1000, 2000, 5000, 10000]

    print(f"\nBenchmark with {num_departments} departments")
    print(f"{'Students':<12} {'Time (sec)':<12} {'Ratio vs previous'}")
    print("-" * 45)

    prev_time = None
    for size in sizes:
        elapsed = run_benchmark(size, num_departments)
        ratio = f"{elapsed / prev_time:.2f}x" if prev_time else "—"
        print(f"{size:<12} {elapsed:<12.6f} {ratio}")
        prev_time = elapsed

    print("\nHow to read the ratio:")
    print("  ~2x when input doubles = O(n) linear")
    print("  ~4x when input doubles = O(n²) quadratic")
    print("  ~1x when input doubles = O(log n) logarithmic")


if __name__ == "__main__":
    main()

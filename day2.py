"""
Day 2 — Python Basics (GenAI Challenge)

What this file demonstrates:
- Variables + basic math
- Conditionals (if/elif/else)
- Loops (for + while)
- Functions (return values)
- Lists + list comprehensions

Run:
python3 day2_python_basics.py
"""

# ------------------ 1) VARIABLES & BASIC OPERATIONS ------------------ #

def demo_variables_and_math():
    print("\n=== 1) Variables & Basic Operations ===")

    full_name = "Kevin"
    age = 21
    gpa = 3.7
    is_coder = True

    print(f"Name: {full_name}")
    print(f"Age: {age}")
    print(f"GPA: {gpa}")
    print(f"Is coder: {is_coder}")

    x = 12
    y = 5
    print("\nMath with x=12, y=5")
    print("x + y =", x + y)
    print("x - y =", x - y)
    print("x * y =", x * y)
    print("x / y =", x / y)
    print("x // y =", x // y)
    print("x % y =", x % y)


# ------------------ 2) CONDITIONALS ------------------ #

def grade_comment(score):
    """Return a short comment based on score."""
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 60:
        return "Needs improvement"
    else:
        return "Try again"

def demo_conditionals():
    print("\n=== 2) Conditionals (if/elif/else) ===")
    test_scores = [95, 82, 67, 40]

    for s in test_scores:
        print(f"Score {s} -> {grade_comment(s)}")


# ------------------ 3) FUNCTIONS ------------------ #

def calc_sum_and_product(a, b):
    """Return (sum, product) of two numbers."""
    return a + b, a * b

def is_even(n):
    """Return True if n is even, else False."""
    return n % 2 == 0

def demo_functions():
    print("\n=== 3) Functions ===")

    s, p = calc_sum_and_product(7, 4)
    print("calc_sum_and_product(7, 4) -> sum:", s, ", product:", p)

    for n in [3, 10, 11, 20]:
        print(f"is_even({n}) -> {is_even(n)}")


# ------------------ 4) LOOPS (FOR + WHILE) ------------------ #

def demo_for_loop(n):
    print("\n=== 4A) For loop: cubes from 1..n ===")
    for i in range(1, n + 1):
        print(i, "^ 3 =", i ** 3)

def demo_while_loop(limit):
    print("\n=== 4B) While loop countdown ===")
    count = limit
    while count > 0:
        print("Countdown:", count)
        count -= 1
    print("Done ✅")


# ------------------ 5) LISTS + LIST COMPREHENSIONS ------------------ #

def demo_lists():
    print("\n=== 5A) Lists ===")

    tools = ["Python", "Git", "VS Code"]
    print("Original list:", tools)

    tools.append("Linux")
    print("After append:", tools)

    print("Looping through list:")
    for t in tools:
        print("-", t)

def squares_list(n):
    """Return list of squares from 0..n."""
    return [i * i for i in range(n + 1)]

def filtered_pairs(a, b):
    """
    Return all (i, j) pairs where:
    i in [0..a], j in [0..b], and i != j
    """
    return [(i, j) for i in range(a + 1) for j in range(b + 1) if i != j]

def demo_list_comprehensions():
    print("\n=== 5B) List Comprehensions ===")

    print("Squares 0..8:", squares_list(8))
    print("Filtered pairs (0..2, 0..2) where i != j:")
    print(filtered_pairs(2, 2))


# ------------------ MAIN ------------------ #

if __name__ == "__main__":
    print("Day 2 Python Basics — Running demos...")

    demo_variables_and_math()
    demo_conditionals()
    demo_functions()
    demo_for_loop(5)
    demo_while_loop(5)
    demo_lists()
    demo_list_comprehensions()

    print("\nAll Day 2 demos completed ✅")

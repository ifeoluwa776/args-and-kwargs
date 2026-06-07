# ARGS
# Sum of numbers
def add_numbers(*args):
    total = 0

    for num in args:
        total += num

    print("Total:", total)

add_numbers(10, 20, 30)

# Display student scores
def display_scores(*scores):
    for score in scores:
        print(score)

display_scores(80, 75, 90, 95)

# Shopping Cart
def shopping_cart(*items):
    print("Items Purchased:")

    for item in items:
        print(item)

shopping_cart("Laptop", "Phone", "Headset")

# KWARGS
# Student Information
def student_info(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student_info(
    name="Joshua",
    age=20,
    course="Computer Science"
)
# Employee Record
def employee(**kwargs):
    print("Employee Details")

    for key, value in kwargs.items():
        print(f"{key}: {value}")

employee(
    name="Mary",
    department="HR",
    salary=150000
)
# Product Information
def product(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

product(
    name="Laptop",
    brand="HP",
    price=450000
)
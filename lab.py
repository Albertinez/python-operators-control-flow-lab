# ==========================================
# Operators and Control Flow Lab Submission
# ==========================================

# ----------- Question 1 -----------
# Declare variables and use arithmetic operators

num1 = 10
num2 = 5

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)


# ----------- Question 2 -----------
# Comparison operators

a = 20
b = 15

print("Is a greater than b?", a > b)
print("Is a equal to b?", a == b)
print("Is a not equal to b?", a != b)


# ----------- Question 3 -----------
# Control flow with if-else

score = 75

if score >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")


# ----------- Question 4 -----------
# Multiple conditions with elif

grade = 85

if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
elif grade >= 70:
    print("Grade: C")
else:
    print("Grade: F")


# ----------- Question 5 -----------
# Logical operators

username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Access Granted")
else:
    print("Access Denied")

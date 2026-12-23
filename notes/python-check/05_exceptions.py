def safe_divide(a, b):
    # try runs the risky code; except catches the specific error instead of crashing
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None

print(safe_divide(10, 2))
print(safe_divide(1, 0))

"""Reusable, defensive command-line input helpers."""

def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be blank. Please try again.")

def read_int(prompt, minimum=None, maximum=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"Please enter a value of at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"Please enter a value no greater than {maximum}.")
            continue
        return value

def read_float(prompt, minimum=None):
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a valid number (for example, 12 or 12.5).")
            continue
        if value != value or value in (float("inf"), float("-inf")):
            print("Please enter a finite number.")
            continue
        if minimum is not None and value < minimum:
            print(f"Please enter a value of at least {minimum}.")
            continue
        return value

def choose_from_menu(title, options):
    """options is a mapping of selection key to display label."""
    print(f"\\n{title}")
    for key, label in options.items():
        print(f"{key}. {label}")
    while True:
        choice = input("Enter your choice: ").strip()
        if choice in options:
            return choice
        print("Invalid selection. Choose one of the displayed options.")

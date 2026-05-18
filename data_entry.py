from datetime import datetime

date_format = "%Y-%m-%d"
CATEGORIES = {
    "I": "Income",
    "E": "Expense"
}

# Get Date Input
def get_date(prompt, allow_default=False):
    date_str = input(prompt)
    if allow_default and not date_str:
        return datetime.today().strftime(date_format)

    try:
        valid_date = datetime.strptime(date_str, date_format)
        return valid_date.strftime(date_format)
    except ValueError:
        print("Invalid date format. Please enter in YYYY-MM-DD format.")
        return get_date(prompt, allow_default)


# Get Amount Input
def get_amount():
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            raise ValueError("Amount must be a non-negative non-zero value.")
        return amount
    except ValueError as e:
        print(e)
        return get_amount()

# Get Category Input
def get_category():
    category = input(
        "Enter the category ('I' for Income or 'E' for Expense): ").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]

    print("Invalid category. Please enter 'I' for Income or 'E' for Expense.")
    return get_category()


# Get Description Input
def get_description():
    return input("Enter a description (optional): ")
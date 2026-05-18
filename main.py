import pandas as pd
import csv
from datetime import datetime
from data_entry import get_date, get_amount, get_category, get_description
import matplotlib.pyplot as plt


class CSV:
    CSV_FILE = "finance_data.csv"
    COLUMNS = ["Date", "Category", "Description", "Amount"]
    FORMAT = "%Y-%m-%d"

    @classmethod
    def initialize_csv(cls):
        try:
            pd.read_csv(cls.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=cls.COLUMNS)
            df.to_csv(cls.CSV_FILE, index=False)

    @classmethod
    def add_entry(cls, date, category, description, amount):
        new_entry = {
            "Date": date,
            "Category": category,
            "Description": description,
            "Amount": amount
        }

        with open(cls.CSV_FILE, mode='a', newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.COLUMNS)
            writer.writerow(new_entry)
        print("Entry added successfully!")

    @classmethod
    def get_transactions(cls, start_date, end_date):
        df = pd.read_csv(cls.CSV_FILE)
        df["Date"] = pd.to_datetime(df["Date"], format=CSV.FORMAT)
        start_date = datetime.strptime(start_date, CSV.FORMAT)
        end_date = datetime.strptime(end_date, CSV.FORMAT)

        mask = (df["Date"] >= start_date) & (df["Date"] <= end_date)
        filtered_df = df.loc[mask]

        if filtered_df.empty:
            print("No transactions found in the specified date range.")
        else:
            print(
                f"Transactions from {start_date.strftime(CSV.FORMAT)} to {end_date.strftime(CSV.FORMAT)}:")
            print(filtered_df.to_string(index=False, formatters={
                  "Date": lambda x: x.strftime(CSV.FORMAT)}))

            total_income = filtered_df[filtered_df["Category"]
                                       == "Income"]["Amount"].sum()
            total_expense = filtered_df[filtered_df["Category"]
                                        == "Expense"]["Amount"].sum()

            print(f"\nTotal Income: ${total_income:.2f}")
            print(f"Total Expense: ${total_expense:.2f}")
            print(f"Net Total: ${total_income - total_expense:.2f}")

        # FIX 1: Explicitly return the dataframe back to main()
        return filtered_df


def add():
    CSV.initialize_csv()
    date = get_date(
        "Enter the date (YYYY-MM-DD) or press Enter for today: ", allow_default=True)
    category = get_category()
    description = get_description()
    amount = get_amount()
    CSV.add_entry(date, category, description, amount)


def plot_transactions(df):
    # Make a copy to avoid modifying the original dataframe
    df = df.copy()

    # Ensure Amount is numeric
    df["Amount"] = pd.to_numeric(df["Amount"])

    # Set Date as index
    df.set_index("Date", inplace=True)

    # Create daily aggregates for income and expense separately
    # Only select numeric columns for resampling
    income_df = (
        df[df["Category"] == "Income"]
        .resample("D")["Amount"]
        .sum()
        .fillna(0)
    )

    expense_df = (
        df[df["Category"] == "Expense"]
        .resample("D")["Amount"]
        .sum()
        .fillna(0)
    )

    plt.figure(figsize=(10, 5))
    plt.plot(income_df.index, income_df.values,
             label="Income", color="g", marker='o')
    plt.plot(expense_df.index, expense_df.values,
             label="Expense", color="r", marker='o')
    plt.xlabel("Date")
    plt.ylabel("Amount ($)")
    plt.title("Income and Expenses Over Time")
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Rotate x-axis labels for better readability
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


def main():
    while True:
        print("\nPersonal Finance Tracker")
        print("1. Add a new transaction")
        print("2. View transactions by date range")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == '1':
            add()
        elif choice == '2':
            start_date = get_date("Enter the start date (YYYY-MM-DD): ")
            end_date = get_date("Enter the end date (YYYY-MM-DD): ")
            filtered_df = CSV.get_transactions(start_date, end_date)

            # Extra safety check: Only ask to plot if dataframe actually contains data
            if filtered_df is not None and not filtered_df.empty:
                if input("Do you want to see a plot of the transactions? (y/n): ").lower() == 'y':
                    plot_transactions(filtered_df)
        elif choice == '3':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

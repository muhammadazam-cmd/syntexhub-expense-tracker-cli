import pandas as pd
import sys
import os
import matplotlib.pyplot as plt

FILE = "expenses.csv"


# ➕ Add Entry (income/expense)
def add_entry(date, category, amount, type_):
    data = {
        "date": date,
        "category": category,
        "amount": float(amount),
        "type": type_
    }

    df = pd.DataFrame([data])

    if os.path.exists(FILE):
        df.to_csv(FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(FILE, index=False)

    print("✅ Entry added successfully!")


# 📊 Monthly Summary
def show_summary():
    if not os.path.exists(FILE):
        print("❌ No data found.")
        return

    df = pd.read_csv(FILE)
    df['date'] = pd.to_datetime(df['date'])

    summary = df.groupby(df['date'].dt.to_period("M"))['amount'].sum()

    print("\n📊 Monthly Summary:")
    print(summary)


# 📤 Export to Excel
def export_excel():
    if not os.path.exists(FILE):
        print("❌ No data found.")
        return

    df = pd.read_csv(FILE)
    df.to_excel("expenses.xlsx", index=False)

    print("✅ Data exported to expenses.xlsx")


# 📈 Create Chart
def create_chart():
    if not os.path.exists(FILE):
        print("❌ No data found.")
        return

    df = pd.read_csv(FILE)

    chart_data = df.groupby("category")["amount"].sum()

    chart_data.plot(kind="bar")
    plt.title("Expenses by Category")
    plt.savefig("chart.png")

    print("✅ Chart saved as chart.png")


# ▶️ Main CLI Program
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\nUsage:")
        print("Add: python expense_tracker.py add date category amount type")
        print("Summary: python expense_tracker.py summary")
        print("Export: python expense_tracker.py export")
        print("Chart: python expense_tracker.py chart")

    else:
        command = sys.argv[1]

        if command == "add":
            if len(sys.argv) != 6:
                print("❌ Invalid input")
            else:
                _, _, date, category, amount, type_ = sys.argv
                add_entry(date, category, amount, type_)

        elif command == "summary":
            show_summary()

        elif command == "export":
            export_excel()

        elif command == "chart":
            create_chart()

        else:
            print("❌ Invalid command")
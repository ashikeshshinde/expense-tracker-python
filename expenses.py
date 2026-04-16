from database import conn, cursor
import matplotlib.pyplot as plt

from collections import defaultdict

# ------------------- ADD EXPENSE -------------------
def add_expense(description, amount, category, date):
    """
    Add a new expense to the database safely.
    """
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        amount = 0

    cursor.execute(
        "INSERT INTO expenses (description, amount, category, date) VALUES (?, ?, ?, ?)",
        (description, amount, category, date)
    )
    conn.commit()


# ------------------- GET EXPENSES -------------------
def get_expenses():
    """
    Fetch all expenses from DB with a stable order.
    Returns list of tuples: (id, description, amount, category, date)
    """
    cursor.execute("SELECT id, description, amount, category, date FROM expenses")
    rows = cursor.fetchall()
    return rows

# ------------------- DELETE EXPENSE -------------------
def delete_expense(expense_id):
    try:
        cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        conn.commit()
        return True, "Expense deleted successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"

# ------------------- UPDATE EXPENSE -------------------
def update_expense(expense_id, description, amount, category, date):
    try:
        amount = float(amount)
        cursor.execute(
            "UPDATE expenses SET description=?, amount=?, category=?, date=? WHERE id=?",
            (description, amount, category, date, expense_id)
        )
        conn.commit()
        return True, "Expense updated successfully"
    except Exception as e:
        return False, f"Error: {str(e)}"
# ------------------- SEARCH EXPENSE -------------------
def search_expenses(category):
    cursor.execute(
        "SELECT * FROM expenses WHERE category LIKE ?",
        (f"%{category}%",)
    )
    return cursor.fetchall()

# ------------------- CATEGORY PIE CHART -------------------
def show_category_chart():
    """
    Display a pie chart of total expenses by category.
    Ignores invalid amounts or empty categories.
    """
    data = get_expenses()
    category_totals = {}

    for row in data:
        description = row[1]
        amount_raw = row[2]
        category = row[3]
        try:
            amount = float(amount_raw)
        except:
            continue  # skip invalid amount

        if not category:
            continue  # skip empty category
        category = category.lower()
        category_totals[category] = category_totals.get(category, 0) + amount

    categories = list(category_totals.keys())
    totals = list(category_totals.values())

    if not totals or sum(totals) == 0:
        print("No expenses to show in category chart.")
        return

    plt.pie(totals, labels=categories, autopct="%1.1f%%", startangle=90)
    plt.title("Expenses by Category")
    plt.show()


# ------------------- MONTHLY BAR CHART -------------------
def show_monthly_chart():
    """
    Display a bar chart of total expenses by month.
    Ignores invalid amounts or empty dates.
    """
    data = get_expenses()
    print("Data for monthly chart:", data)  # Debugging line
    monthly_totals = defaultdict(float)

    for row in data:
        try:
         amount=float(row[2])
        except(ValueError, TypeError):
            print(f"Skipping row with invalid amount:", row[2])
            continue  # skip invalid amount

        date = row[4]

        if not date:
            print("Invalid date:", date)
            continue  # skip invalid dates
        try:
            parts = date.split("-")
            if len(parts) == 3:
                month = parts[0] + "-" + parts[1]  # YYYY-MM
        
            else:
                continue
        except:
            continue
        monthly_totals[month] += amount
    
    print("Monthly totals:", monthly_totals)  # Debugging line

    if not monthly_totals:
        print("No valid monthly data to show.")
        return
    
    import matplotlib.pyplot as plt
    months = sorted(monthly_totals.keys())
    totals = [monthly_totals[m] for m in months]

    plt.bar(months, totals, color="skyblue")
    plt.xlabel("Month")
    plt.ylabel("Total Amount")
    plt.title("Monthly Expenses")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
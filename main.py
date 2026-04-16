from ui.login_ui import open_login
from database import conn, cursor
if __name__ == "__main__":
    open_login()
def add_expenses():
    amount = float(input("Enter amount: "))  #coverting the integer into float
    category = input("Enter category: ")
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD): ")
    cursor.execute(
        "INSERT INTO expenses (description, amount, category, date) VALUES(?, ?, ?, ?)",
         (description, amount, category, date) 
    )                               #SQL command execute
    conn.commit()
    print("Expenses added successfully...")

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall() #rows convert into list in a database
    print("\nAll Expenses:\n")#all expences means ID, amount, category, description, date
    for row in rows: #for loop to print the rows in a list
        print(row)

def category_report():   #group by category and sum of amount
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    print("\nCategory Report:\n")
    for row in rows:
        print(f"Category: {row[0]}, Total Amount: {row[1]}")

def monthly_report(): #group by month and sum of amount
    cursor.execute("SELECT substr(date, 1, 7), SUM(amount) FROM expenses GROUP BY substr(date, 1, 7)")
    rows = cursor.fetchall()
    print("\nMonthly Expense Report:\n")
    for row in rows:
        print(f"Month: {row[0]}, Total Amount: {row[1]}")

def delete_expenses(): #delete the expenses by id
    expenses_id = input("Enter Expenses ID to Delete")
    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expenses_id,)
    )
    conn.commit()
    print("Expenses Deleted Successfully")

def search_expenses(): #search the expenses by category
   category = input("Enter category to search: ")
   cursor.execute("SELECT * FROM expenses WHERE category = ?", 
                  (category,)
                )
   rows = cursor.fetchall()
   print("\nsearch result:\n")
   for row in rows:
       print(row)


    
def update_expenses(): #update the expenses by id
    expenses_id = input("Enter Expenses ID to Update: ")
    new_amount = float(input("Enter new amount: "))
    new_category = input("Enter new category: ")
    new_description = input("Enter new description: ")
    new_date = input("Enter new date (YYYY-MM-DD): ")

    cursor.execute(
        "UPDATE expenses SET amount = ?, category = ?, description = ?, date = ? WHERE id = ?",
        (new_amount, new_category, new_description, new_date, expenses_id)
    )
    conn.commit()
    print("Expenses updated successfully...")
 
conn.close()    
























































from database import cursor
cursor.execute('SELECT id, amount, category, description, date FROM expenses')
rows = cursor.fetchall()
print('rows:', rows)
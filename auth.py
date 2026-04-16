from database import conn, cursor

# ------------------- REGISTER FUNCTION -------------------
def register_user(username, password):
    username = username.strip()
    password = password.strip()
    
    if not username or not password:
        return False, "Username and password cannot be empty"
    
    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        conn.commit()
        return True, "Registration successful"
    except Exception as e:
        # Handle duplicate username or other DB errors
        return False, f"Error: {str(e)}"

# ------------------- LOGIN FUNCTION -------------------
def login_user(username, password):
    username = username.strip()
    password = password.strip()
    
    if not username or not password:
        return False, "Username and password cannot be empty"
    
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )
    user = cursor.fetchone()
    
    if user:
        # user = tuple from DB (id, username, password)
        return True, user
    else:
        return False, "Invalid username or password"
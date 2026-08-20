import sqlite3
connection = sqlite3.connect("test.db")
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    city TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    product TEXT NOT NULL,
    amount REAL NOT NULL CHECK(amount >= 0),
    status TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

cursor.execute("SELECT COUNT(*) FROM users")

if cursor.fetchone()[0] == 0:

    users = [
        ("Bala", "bala@gmail.com", "Coimbatore"),
        ("Arun", "arun@gmail.com", "Chennai"),
        ("karthik", "karthik@gmail.com", "Bangalore"),
        ("varun","varun@gmail.com","mumbai")
    ]

    cursor.executemany("""
    INSERT INTO users (name, email, city)
    VALUES (?, ?, ?)
    """, users)

    cursor.execute("SELECT id, email FROM users")

    user_ids = {
        email: user_id
        for user_id, email in cursor.fetchall()
    }

    orders = [
        (user_ids["bala@gmail.com"], "Laptop", 70000, "Delivered"),
        (user_ids["bala@gmail.com"], "Keyboard", 5000, "Shipped" ),
        (user_ids["arun@gmail.com"], "Monitor", 15000, "Delivered"),
        (user_ids["arun@gmail.com"], "Headphones", 4000, "Pending"),
        (user_ids["karthik@gmail.com"], "Tablet", 25000, "Delivered")    
    ]

    cursor.executemany("""
    INSERT INTO orders
    (user_id, product, amount, status)
    VALUES (?, ?, ?, ?)
    """, orders)

    connection.commit()

    print("Database created and sample data inserted.")

else:
    print("Database already contains data.")

connection.close()
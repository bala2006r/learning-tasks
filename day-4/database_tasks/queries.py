import sqlite3

connection = sqlite3.connect("test.db")
cursor = connection.cursor()

print("\n1. All Users")
cursor.execute("""
SELECT *
FROM users
""")
for row in cursor.fetchall():
    print(row)


print("\n2. User Name and Email")
cursor.execute("""
SELECT name, email
FROM users
""")
for row in cursor.fetchall():
    print(row)



print("\n3. Users from Coimbatore")

cursor.execute("""
SELECT *
FROM users
WHERE city = ?
""", ("Coimbatore",))
for row in cursor.fetchall():
    print(row)




print("\n4. Orders above 10000")

cursor.execute("""
SELECT product, amount
FROM orders
WHERE amount > ?
""", (10000,))
for row in cursor.fetchall():
    print(row)


print("\n5. Orders from Highest to Lowest")

cursor.execute("""
SELECT product, amount
FROM orders
ORDER BY amount DESC
""")
for row in cursor.fetchall():
    print(row)


print("\n6.Total Number of Orders")

cursor.execute("""
SELECT COUNT(*)
FROM orders
""")

print(cursor.fetchone()[0])


print("\n7. Total Sales and Average Order Value")
cursor.execute("""
SELECT
    SUM(amount),
    AVG(amount)
FROM orders
""")
print(cursor.fetchone())


print("\n8. Orders Grouped by Status")
cursor.execute("""
SELECT
    status,
    COUNT(*)
FROM orders
GROUP BY status
""")
for row in cursor.fetchall():
    print(row)


print("\n9. Total Spending Per User")

cursor.execute("""
SELECT
    user_id,
    SUM(amount)
FROM orders
GROUP BY user_id
""")

for row in cursor.fetchall():
    print(row)


print("\n10. Users and Their Orders")
cursor.execute("""
SELECT
    u.name,
    o.product,
    o.amount,
    o.status
FROM users AS u
INNER JOIN orders AS o
    ON u.id = o.user_id
""")

for row in cursor.fetchall():
    print(row)


connection.close()
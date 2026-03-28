import mysql.connector
from mysql.connector import Error

conn = None
cursor = None

try:
    # 1️⃣ CONNECT TO MYSQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="B104@Kailashtower"
    )
    
    if conn.is_connected():
        print("✅ Database connected successfully")
except Error as e:
    print(f"❌ Error: {e}") 

cursor = conn.cursor()

# select the database
cursor.execute("USE customer_behaviour")


# 3️⃣ CREATE TABLE: PRODUCTS
cursor.execute("""
        CREATE TABLE customer_purchases (
        customer_id INT PRIMARY KEY,
        age INT,
        gender VARCHAR(10),
        item_purchased VARCHAR(50),
        category VARCHAR(30),
        purchase_amount DECIMAL(10,2),
        location VARCHAR(50),
        size VARCHAR(5),
        color VARCHAR(30),
        season VARCHAR(15),
        review_rating DECIMAL(2,1),
        subscription_status VARCHAR(5),
        shipping_type VARCHAR(30),
        discount_applied VARCHAR(5),
        promo_code_used VARCHAR(5),
        previous_purchases INT,
        payment_method VARCHAR(20),
        frequency_of_purchases VARCHAR(20))             
    """)

# 🔟 COMMIT CHANGES
try:
    conn.commit()
    print("✅ All tables created successfully")

except Error as e:
    print("❌ MySQL Error:", e)

finally:
    # SAFELY CLOSE RESOURCES
    if cursor is not None:
        cursor.close()

    if conn is not None and conn.is_connected():
        conn.close()
        print("🔒 MySQL connection closed")


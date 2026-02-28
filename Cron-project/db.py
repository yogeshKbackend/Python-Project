import mysql.connector


# Create Database Automatically
def create_database():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )

    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS cron_db")

    cursor.close()
    conn.close()



# Create Table Automatically
def create_table():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="cron_db"
    )

    cursor = conn.cursor()

    query = """
    CREATE TABLE IF NOT EXISTS records(

        id INT AUTO_INCREMENT PRIMARY KEY,

        name VARCHAR(50),

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """

    cursor.execute(query)

    conn.commit()

    cursor.close()
    conn.close()



# Get Connection
def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="cron_db"
    )
import mysql.connector
import csv
import datetime
import os


def backup_job():

    try:

        # Folder create if not exists
        folder = "backup"
        if not os.path.exists(folder):
            os.makedirs(folder)

        # Timestamp file name
        filename = folder + "/backup_" + str(int(datetime.datetime.now().timestamp())) + ".csv"

        # DB connection
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="cron_db"
        )

        cursor = conn.cursor()

        
        table_name = "records"

        cursor.execute(f"SELECT * FROM {table_name}")

        rows = cursor.fetchall()

        # Column names
        column_names = [i[0] for i in cursor.description]

        # Write CSV
        with open(filename, "w", newline="", encoding="utf-8") as f:

            writer = csv.writer(f)

            writer.writerow(column_names)  # Header

            writer.writerows(rows)  # Data

        print("CSV Backup Created:", filename)

        cursor.close()
        conn.close()


    except Exception as e:

        print("Backup Error:", e)
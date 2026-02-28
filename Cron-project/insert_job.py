from db import get_connection
import random


def insert_job():

    try:

        conn = get_connection()

        cursor = conn.cursor()

        records = []

        # Batch Insert
        for i in range(100):

            name = "User_" + str(random.randint(1,10000))

            records.append((name,))


        query = "INSERT INTO records(name) VALUES(%s)"

        cursor.executemany(query, records)

        conn.commit()

        print("Inserted:", len(records))


        cursor.close()
        conn.close()


    except Exception as e:

        print("Insert Error:", e)
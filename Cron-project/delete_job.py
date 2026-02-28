from db import get_connection

CHUNK_SIZE = 50


def delete_job():

    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Step 1: Count total records
        cursor.execute("SELECT COUNT(*) FROM records")
        total_records = cursor.fetchone()[0]

        print("Total Records:", total_records)

        # Step 2: Check if records are enough
        if total_records < CHUNK_SIZE:
            print("Not enough records to delete")
            return

        # Step 3: Delete last records (highest id first)
        query = """
        DELETE FROM records
        WHERE id IN (
            SELECT id FROM (
                SELECT id FROM records
                ORDER BY id DESC
                LIMIT %s
            ) AS temp
        )
        """

        cursor.execute(query, (CHUNK_SIZE,))
        conn.commit()

        print("Deleted:", cursor.rowcount)

        cursor.close()
        conn.close()

    except Exception as e:
        print("Delete Error:", e)
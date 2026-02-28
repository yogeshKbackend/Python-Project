import schedule
import time

from insert_job import insert_job
from delete_job import delete_job
from backup_job import backup_job

from db import create_database, create_table


print("Starting System...")


# Auto DB Setup
create_database()

create_table()

print("Database Ready")


print("Cron Jobs Started...")


# Insert every 20 sec
schedule.every(10).seconds.do(insert_job)

# Delete every 40 sec
schedule.every(20).seconds.do(delete_job)

# Backup every 
schedule.every(30).seconds.do(backup_job)


while True:

    schedule.run_pending()

    time.sleep(1)
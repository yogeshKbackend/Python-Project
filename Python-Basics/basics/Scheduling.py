# Scheduling in Python using the schedule library
# scheduling is a way to run a function or a block of code at a specific time or after a certain interval.
# The schedule library is a simple and easy-to-use library for scheduling tasks in Python.

import schedule
import time

# Define a function to be scheduled
def job():
    print("Hello, this is a scheduled job!")    

# Schedule the job to run every 5 seconds
schedule.every(5).seconds.do(job)

# Keep the script running to allow the scheduled job to execute
while True:
    schedule.run_pending()
    time.sleep(1)  # Sleep for a short time to prevent high CPU usage
# In this example, the job function will be executed every 5 seconds. The while loop keeps the script running and checks for any pending scheduled jobs to execute.
#  The time.sleep(1) is used to prevent the loop from consuming too much CPU resources.


# You can also schedule jobs to run at specific times, such as every day at a certain hour, or every Monday at a certain time. For example:
# Schedule the job to run every day at 10:00 AM
schedule.every().day.at("10:00").do(job)
# Schedule the job to run every Monday at 9:00 AM
schedule.every().monday.at("09:00").do(job)
# You can also schedule jobs to run after a certain interval, such as every 10 minutes or every hour. For example:
# Schedule the job to run every 10 minutes
schedule.every(10).minutes.do(job)
# Schedule the job to run every hour

schedule.every().hour.do(job)
# The schedule library provides a simple and flexible way to schedule tasks in Python, making it easy to automate repetitive tasks or run functions at specific times.

# Note: To use the schedule library, you need to install it first using pip:
# pip install schedule
# You can find more information about the schedule library and its usage in the official documentation: https://schedule.readthedocs.io/en/stable/


import smtplib
import schedule
import time
from datetime import datetime

# ========== YOUR DETAILS ==========
sender_email = "srinivasreddybranham2004@gmail.com"
app_password = "kgxqmydedjxyrkax"   # no spaces
receiver_email = "srinivasreddybranham2004@gmail.com"
# ==================================

# Take user input
message_body = input("Enter your email message: ")
date_input = input("Enter date (YYYY-MM-DD): ")
time_input = input("Enter time (HH:MM in 24-hour format): ")

# Convert to datetime
target_time = datetime.strptime(date_input + " " + time_input, "%Y-%m-%d %H:%M")

print("\nScheduler started...")
print("Email will be sent at:", target_time)

def send_email():
    try:
        message = f"Subject: Scheduled Email\n\n{message_body}"

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.sendmail(sender_email, receiver_email, message)

        print("Email Sent Successfully!")
    except Exception as e:
        print("Error sending email:", e)

def check_time():
    if datetime.now() >= target_time:
        send_email()
        return schedule.CancelJob

schedule.every(5).seconds.do(check_time)

while True:
    schedule.run_pending()
    time.sleep(1)

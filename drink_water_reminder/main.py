import time
from plyer import notification

while True:
    notification.notify(
        title="Time to take some water!",
        message="You've been working for a while. Please take some water.",
        app_name="water Reminder",
        timeout=10  # Notification will stay for 10 seconds
    )
    time.sleep(3600)  # Wait for 1 hour before showing the next notification
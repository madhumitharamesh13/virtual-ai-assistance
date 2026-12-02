from datetime import datetime

def get_current_date():
    # Return the current date
    return datetime.now().strftime("%A, %d %B %Y")

def get_current_time():
    # Return the current time
    return datetime.now().strftime("%I:%M:%S %p")

def get_current_datetime():
    # Return the current date and time
    return datetime.now().strftime("%A, %d %B %Y, %I:%M:%S %p")
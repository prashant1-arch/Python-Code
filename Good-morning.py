import time
current_time = time.strftime("%H")
current_time = int(current_time)
if current_time < 12:
    print("Good Morning")
elif current_time < 17:
    print("Good Afternoon")
else:
    print("Good Night")



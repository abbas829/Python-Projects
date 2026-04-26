# Import the 'tkinter' library for building the window/interface
from tkinter import *
# Import 'datetime' to get the current real-world time
import datetime
# Import 'time' to manage delays (like waiting 1 second between checks)
import time
# Import 'winsound' to play a sound on Windows computers
import winsound
# Import 'threading' so the alarm can run in the background without freezing the window
from threading import *

# 1. SETUP THE MAIN WINDOW
root = Tk()
root.title("Python Alarm Clock")
root.geometry("400x250")

# This variable acts as a "switch." If True, the alarm is active.
alarm_running = False

# 2. THE THREADING FUNCTION
# In Tkinter, if you run a "while True" loop, the window will freeze and stop responding.
# To fix this, we use Threading to run the 'alarm' function in a separate "lane."
def Threading():
    global alarm_running
    alarm_running = True
    # 'daemon=True' ensures that if you close the window, the background alarm also stops.
    t1 = Thread(target=alarm, daemon=True) 
    t1.start()

# 3. THE LOGIC FUNCTION (The "Brain" of the alarm)
def alarm():
    # .get() retrieves whatever the user currently has selected in the dropdown menus
    target = f"{hour.get()}:{minute.get()}:{second.get()}"
    print(f"Alarm set for: {target}")
    
    # This loop keeps running while the switch (alarm_running) is True
    while alarm_running:
        # Pause for 1 second so the computer doesn't work too hard checking 1000 times a second
        time.sleep(1)
        
        # Get the current system time in the exact same format (Hour:Minute:Second)
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
        # Compare the real time with the user's selected time
        if current_time == target:
            print("Time to Wake up!")
            # Play a simple system "Beep" sound
            winsound.MessageBeep() 
            # Break stops the loop once the alarm has gone off
            break

# 4. BUILDING THE USER INTERFACE (UI)
# A Label is just text displayed on the screen
Label(root, text="Alarm Clock", font="Helvetica 20 bold", fg="red").pack(pady=10)

# A Frame is like an invisible box used to group other widgets (like the dropdowns) together
frame = Frame(root)
frame.pack()

# Create lists of numbers for Hours (0-23) and Minutes/Seconds (0-59)
# The 'f"{i:02d}"' part ensures numbers look like "01" instead of just "1"
hours_list = [f"{i:02d}" for i in range(24)]
minutes_list = [f"{i:02d}" for i in range(60)]

# StringVar is a special Tkinter variable that tracks what is selected in the menu
hour = StringVar(root)
hour.set(hours_list[0]) # Default value
# OptionMenu is a dropdown list
OptionMenu(frame, hour, *hours_list).pack(side=LEFT)

minute = StringVar(root)
minute.set(minutes_list[0])
OptionMenu(frame, minute, *minutes_list).pack(side=LEFT)

second = StringVar(root)
second.set(minutes_list[0])
OptionMenu(frame, second, *minutes_list).pack(side=LEFT)

# The Button calls the 'Threading' function when clicked
Button(root, text="Set Alarm", font="Helvetica 15", bg="#4CAF50", fg="white", command=Threading).pack(pady=20)

# 5. START THE PROGRAM
# This keeps the window open until you click the 'X'
root.mainloop()
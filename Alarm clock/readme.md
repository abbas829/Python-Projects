# 🕒 Python Alarm Clock: A Beginner's Guide

Welcome to the **Python Alarm Clock** project! This is a perfect starter project for anyone learning Python because it combines **User Interfaces (UI)**, **Logic Loops**, and **Multitasking (Threading)**.

---

## 🌟 Core Concepts

Building an alarm clock isn't just about the time; it's about making several pieces of technology work together:

### 1. The "Face" (Tkinter)
We use a library called `Tkinter`. It allows us to create windows, buttons, and dropdown menus. Without this, our program would just be text in a black console.

### 2. The "Brain" (Logic)
The core logic is a **Comparison Loop**. 
- The computer knows the **Current Time** (using `datetime`).
- It knows your **Target Time** (what you selected).
- It constantly asks: *"Is Current Time == Target Time?"*

### 3. The "Secret Ingredient" (Threading)
This is the most important concept for beginners. 
- Usually, a program runs one line at a time. If we tell the program to "Wait for the alarm" in a loop, it stops looking at the window, and the window "Freezes."
- **Threading** allows the program to do two things at once:
    1. Keep the window responsive (Main Thread).
    2. Check the time in the background (Background Thread).

---

## 🛠️ How the Logic Works (Step-by-Step)

```mermaid
graph TD
    A[Start Program] --> B[User selects Hour:Min:Sec]
    B --> C[Click 'Set Alarm' Button]
    C --> D[Threading Starts Background Task]
    D --> E{Is it Alarm Time?}
    E -- No --> F[Wait 1 Second]
    F --> E
    E -- Yes --> G[Play Sound!]
    G --> H[Stop Loop]
```

### 1. Setting the Target
When you click the button, the program grabs the values from the dropdown menus and combines them into a string like `"14:30:00"`.

### 2. The Constant Check
The background thread runs a `while` loop. Inside this loop, it gets the current system time every second. 

### 3. The Comparison
```python
if current_time == target:
    # Wake up!
```
As soon as the strings match exactly, the condition becomes `True`, and the computer triggers the sound.

---

## 🚀 How to Run

1.  **Prerequisites**: You need Python installed. This project uses `winsound`, which is built into **Windows**.
2.  **Execution**: Run the script using:
    ```bash
    python alarm_clock.py
    ```
3.  **Usage**:
    - Select your desired Hour, Minute, and Second.
    - Click **Set Alarm**.
    - Keep the window open! The background thread will handle the rest.

---

## 📚 What You'll Learn
- How to create **Dropdown Menus** (`OptionMenu`).
- How to use **Variables** that update the UI (`StringVar`).
- How to format time strings (`strftime`).
- How to prevent UI freezing using `threading.Thread`.

Happy Coding! 🐍⚡

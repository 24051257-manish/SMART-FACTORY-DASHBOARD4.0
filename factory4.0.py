import tkinter as tk
from tkinter import ttk
import random
import time

def update_data():
    temp = random.randint(20,40)                  
    vibration = round(random.uniform(0.5, 3.5), 2) 
    speed = random.randint(200, 500)               

    temp_value.config(text=f"{temp} °C")
    vib_value.config(text=f"{vibration} Hz")
    speed_value.config(text=f"{speed} units/hr")
    
    temp_bar["value"] = temp
    vib_bar["value"] = vibration * 25   
    speed_bar["value"] = (speed - 200) /3  

    
    if temp > 35 or vibration > 3:
        status_label.config(text="⚠️ Maintenance Needed", fg="red")
    elif temp < 25:
        status_label.config(text="🟡 Machine Cooling Down", fg="orange")
    else:
        status_label.config(text="✅ Machine Healthy", fg="green")

    last_updated_label.config(text=f"Last Updated: {time.strftime('%H:%M:%S')}")

    root.after(3000, update_data)

def update_time():
    current_time = time.strftime("%Y-%m-%d  %H:%M:%S")
    time_label.config(text=f"⏰ {current_time}")
    root.after(1000, update_time)

root = tk.Tk()
root.title("🏭 Smart Factory Dashboard")
root.geometry("460x520")
root.config(bg="#e3f2fd")

title = tk.Label(
    root,
    text="🏭 SMART FACTORY DASHBOARD",
    font=("Arial", 18, "bold"),
    bg="#e3f2fd",
    fg="#0d47a1"
)
title.pack(pady=10)

time_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "italic"),
    bg="#e3f2fd",
    fg="#1a237e"
)
time_label.pack(pady=5)

frame = tk.Frame(root, bg="#bbdefb", bd=3, relief="ridge", padx=10, pady=10)
frame.pack(pady=10)

tk.Label(frame, text="🌡️ Temperature:", font=("Arial", 14), bg="#bbdefb").grid(row=0, column=0, sticky="w", pady=8)
temp_value = tk.Label(frame, text="-- °C", font=("Arial", 14, "bold"), bg="#bbdefb")
temp_value.grid(row=0, column=1, pady=8, padx=10)
temp_bar = ttk.Progressbar(frame, orient="horizontal", length=200, maximum=100)
temp_bar.grid(row=0, column=2, padx=5)

tk.Label(frame, text="⚙️ Vibration:", font=("Arial", 14), bg="#bbdefb").grid(row=1, column=0, sticky="w", pady=8)
vib_value = tk.Label(frame, text="-- Hz", font=("Arial", 14, "bold"), bg="#bbdefb")
vib_value.grid(row=1, column=1, pady=8, padx=10)
vib_bar = ttk.Progressbar(frame, orient="horizontal", length=200, maximum=100)
vib_bar.grid(row=1, column=2, padx=5)

tk.Label(frame, text="⚡ Speed:", font=("Arial", 14), bg="#bbdefb").grid(row=2, column=0, sticky="w", pady=8)
speed_value = tk.Label(frame, text="-- units/hr", font=("Arial", 14, "bold"), bg="#bbdefb")
speed_value.grid(row=2, column=1, pady=8, padx=10)
speed_bar = ttk.Progressbar(frame, orient="horizontal", length=200, maximum=100)
speed_bar.grid(row=2, column=2, padx=5)

status_label = tk.Label(
    root,
    text="Initializing...",
    font=("Arial", 14, "bold"),
    bg="#e3f2fd"
)
status_label.pack(pady=20)

last_updated_label = tk.Label(
    root,
    text="Last Updated: --:--:--",
    font=("Arial", 10, "italic"),
    bg="#e3f2fd",
    fg="#1a237e"
)
last_updated_label.pack(pady=5)

footer = tk.Label(
    root,
    text="Developed by Manish Kumar Sahoo",
    bg="#e3f2fd",
    font=("Arial", 10),
    fg="#0d47a1"
)
footer.pack(side="bottom", pady=10)

update_data()
update_time()
root.mainloop()

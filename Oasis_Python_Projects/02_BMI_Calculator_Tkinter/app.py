import tkinter as tk
from tkinter import messagebox

def compute_bmi(weight, height):
    return weight / (height * height)

def categorize(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 24.9:
        return "Normal weight"
    elif bmi < 29.9:
        return "Overweight"
    return "Obese"

def on_calculate():
    try:
        w = float(weight_var.get())
        h_cm = float(height_var.get())
        if w <= 0 or h_cm <= 0:
            raise ValueError
        h = h_cm / 100.0
        bmi = compute_bmi(w, h)
        result_var.set(f"BMI: {bmi:.2f} — {categorize(bmi)}")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter positive numeric values.")

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("360x220")

tk.Label(root, text="Weight (kg)").pack(pady=(12, 0))
weight_var = tk.StringVar()
tk.Entry(root, textvariable=weight_var).pack()

tk.Label(root, text="Height (cm)").pack(pady=(12, 0))
height_var = tk.StringVar()
tk.Entry(root, textvariable=height_var).pack()

tk.Button(root, text="Calculate", command=on_calculate).pack(pady=12)

result_var = tk.StringVar(value="BMI: —")
tk.Label(root, textvariable=result_var, font=("Arial", 12, "bold")).pack(pady=6)

root.mainloop()

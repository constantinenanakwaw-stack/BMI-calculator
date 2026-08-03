import tkinter as tk
from tkinter import ttk


def calculate_bmi(weight, height, metric=True):
    if height <= 0:
        raise ValueError("Height must be greater than zero.")

    if metric:
        return weight / (height ** 2)
    return (weight * 703) / (height ** 2)


def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if 18.5 <= bmi < 25.0:
        return "Normal weight"
    if 25.0 <= bmi < 30.0:
        return "Overweight"
    return "Obese"


def draw_man(canvas: tk.Canvas, bmi: float):
    canvas.delete("all")
    w = int(canvas['width'])
    h = int(canvas['height'])

    scale = max(0.6, min(1.6, bmi / 22.0))
    line_width = max(1, int(2 * scale))

    if bmi < 18.5:
        color = "#4da6ff"
    elif bmi < 25.0:
        color = "#28a745"
    elif bmi < 30.0:
        color = "#ff9900"
    else:
        color = "#d9534f"

    cx = w // 2
    head_r = int(12 * scale)
    canvas.create_oval(cx - head_r, 20 - head_r, cx + head_r, 20 + head_r, fill=color, outline=color)
    canvas.create_line(cx, 20 + head_r, cx, 80, width=line_width, fill=color)
    canvas.create_line(cx - 30, 45, cx + 30, 45, width=line_width, fill=color)
    canvas.create_line(cx, 80, cx - 20, 120, width=line_width, fill=color)
    canvas.create_line(cx, 80, cx + 20, 120, width=line_width, fill=color)


def build_app():
    root = tk.Tk()
    root.title("BMI Calculator")
    root.geometry("600x360")
    root.resizable(False, False)

    main_frame = ttk.Frame(root, padding=12)
    main_frame.pack(fill="both", expand=True)

    header = ttk.Label(main_frame, text="BMI Calculator", font=("Segoe UI", 18, "bold"))
    header.grid(row=0, column=0, columnspan=3, pady=(0, 12))

    unit_var = tk.StringVar(value="Metric")
    ttk.Label(main_frame, text="Unit system:").grid(row=1, column=0, sticky="w")
    unit_menu = ttk.Combobox(main_frame, textvariable=unit_var, values=["Metric", "Imperial"], state="readonly", width=18)
    unit_menu.grid(row=1, column=1, sticky="w", padx=(6, 0))

    ttk.Label(main_frame, text="Weight:").grid(row=2, column=0, sticky="w", pady=(10, 0))
    weight_var = tk.DoubleVar(value=70.0)
    weight_scale = tk.Scale(main_frame, variable=weight_var, orient="horizontal", length=320)
    weight_scale.grid(row=2, column=1, columnspan=2, sticky="w")

    weight_label = ttk.Label(main_frame, text="70 kg")
    weight_label.grid(row=3, column=1, sticky="w", padx=(6, 0))

    ttk.Label(main_frame, text="Height:").grid(row=4, column=0, sticky="w", pady=(10, 0))
    height_var = tk.DoubleVar(value=1.75)
    height_scale = tk.Scale(main_frame, variable=height_var, orient="horizontal", length=320)
    height_scale.grid(row=4, column=1, columnspan=2, sticky="w")

    height_label = ttk.Label(main_frame, text="1.75 m")
    height_label.grid(row=5, column=1, sticky="w", padx=(6, 0))

    canvas = tk.Canvas(main_frame, width=160, height=140, bg="white", highlightthickness=1)
    canvas.grid(row=2, column=3, rowspan=4, padx=(12, 0), pady=(6, 0))

    result_var = tk.StringVar(value="")
    result_label = ttk.Label(main_frame, textvariable=result_var, wraplength=260, justify="center", font=("Segoe UI", 11))
    result_label.grid(row=6, column=0, columnspan=3, pady=(12, 0))

    def configure_for_units(*_):
        if unit_var.get() == "Metric":
            weight_scale.config(from_=20, to=200, resolution=0.5)
            weight_var.set(max(20, min(200, weight_var.get())))
            height_scale.config(from_=1.0, to=2.2, resolution=0.01)
            height_var.set(max(1.0, min(2.2, height_var.get())))
            weight_label.config(text=f"{weight_var.get():.1f} kg")
            height_label.config(text=f"{height_var.get():.2f} m")
        else:
            weight_scale.config(from_=40, to=440, resolution=1)
            weight_var.set(max(40, min(440, weight_var.get())))
            height_scale.config(from_=48, to=84, resolution=1)
            height_var.set(max(48, min(84, height_var.get())))
            weight_label.config(text=f"{int(weight_var.get())} lb")
            height_label.config(text=f"{int(height_var.get())} in")

    def update_labels_from_scales(*_):
        if unit_var.get() == "Metric":
            weight_label.config(text=f"{weight_var.get():.1f} kg")
            height_label.config(text=f"{height_var.get():.2f} m")
        else:
            weight_label.config(text=f"{int(weight_var.get())} lb")
            height_label.config(text=f"{int(height_var.get())} in")

    unit_menu.bind("<<ComboboxSelected>>", configure_for_units)
    weight_scale.config(command=lambda v: update_labels_from_scales())
    height_scale.config(command=lambda v: update_labels_from_scales())

    def on_calculate():
        try:
            weight = float(weight_var.get())
            height = float(height_var.get())
            if weight <= 0 or height <= 0:
                raise ValueError

            metric = unit_var.get() == "Metric"
            bmi = calculate_bmi(weight, height, metric)
            category = get_category(bmi)
            result_var.set(f"BMI: {bmi:.2f}    Category: {category}")
            draw_man(canvas, bmi)
        except Exception:
            result_var.set("Please enter valid positive numbers.")

    calc_button = ttk.Button(main_frame, text="Calculate BMI", command=on_calculate)
    calc_button.grid(row=6, column=3, padx=(12, 0))

    configure_for_units()
    draw_man(canvas, 22)

    return root


def main():
    app = build_app()
    app.mainloop()


if __name__ == "__main__":
    main()

import customtkinter as ctk
import json
from inference import diagnose
from formatter import format_output
from report_saver import save_report

# ------------------- Theme Setup -------------------
ctk.set_appearance_mode("dark")               # Dark Mode
ctk.set_default_color_theme("blue")           # Blue Doctor Theme

# ------------------- Load Symptoms -------------------
with open("data/symptoms.json") as f:
    symptoms_list = json.load(f)


# ------------------- App Window -------------------
app = ctk.CTk()
app.title("🩺 Smart Health Advisor – Medical Expert System")
app.geometry("1100x650")

# ------------------- Main Layout Frames -------------------
left_frame = ctk.CTkFrame(app, width=300, corner_radius=15)
left_frame.pack(side="left", fill="y", padx=10, pady=10)

right_frame = ctk.CTkFrame(app, corner_radius=15)
right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

# ------------------- Title -------------------
title_label = ctk.CTkLabel(
    right_frame,
    text="🩺 Smart Health Advisor",
    font=("Segoe UI", 30, "bold"),
    text_color="#66b3ff"
)
title_label.pack(pady=15)

subtitle_label = ctk.CTkLabel(
    right_frame,
    text="Rule-Based Medical Diagnosis System",
    font=("Segoe UI", 16),
    text_color="#dddddd"
)
subtitle_label.pack(pady=5)

# ------------------- Symptoms Scrollable Area -------------------
scroll_frame = ctk.CTkScrollableFrame(
    left_frame, label_text="Select Symptoms", width=270, height=580
)
scroll_frame.pack(pady=10, padx=10, fill="y")

check_vars = {}

for s in symptoms_list:
    var = ctk.BooleanVar()
    check_vars[s] = var

    ctk.CTkCheckBox(
        scroll_frame,
        text=s,
        variable=var,
        font=("Segoe UI", 14)
    ).pack(anchor="w", pady=3)

# ------------------- Output Box -------------------
output_box = ctk.CTkTextbox(
    right_frame, width=700, height=420, font=("Consolas", 14)
)
output_box.pack(pady=10)

output_box.insert("1.0", "Diagnosis results will appear here...\n")
output_box.configure(state="disabled")

# ------------------- Diagnose Function -------------------
def run_diagnosis():
    selected = [sym for sym, var in check_vars.items() if var.get()]

    if not selected:
        output_box.configure(state="normal")
        output_box.delete("1.0", "end")
        output_box.insert("1.0", "⚠ Please select at least one symptom.")
        output_box.configure(state="disabled")
        return

    results = diagnose(set(selected))

    output_box.configure(state="normal")
    output_box.delete("1.0", "end")

    for disease, data in results:
        formatted = format_output(
            disease,
            data["score"],
            data["matched"],
            data["advice"]
        )
        output_box.insert("end", formatted)

    output_box.configure(state="disabled")

    save_report(selected, results)

# ------------------- Diagnose Button -------------------
diagnose_btn = ctk.CTkButton(
    right_frame,
    text="⚕ Diagnose Now",
    font=("Segoe UI", 20, "bold"),
    fg_color="#007bff",
    hover_color="#3399ff",
    command=run_diagnosis,
    corner_radius=12,
    height=50,
    width=250
)
diagnose_btn.pack(pady=15)

# ------------------- Run App -------------------
app.mainloop()

# ==========================================
# CPU Scheduling Simulator
# Results Display
# ==========================================

import tkinter as tk
from tkinter import ttk


def display_results(parent, results):

    # Results Container
    frame = tk.LabelFrame(
        parent,
        text="Scheduling Results",
        font=("Segoe UI", 13, "bold"),
        bg="#1E293B",
        fg="white",
        padx=10,
        pady=10
    )

    frame.pack(fill="x", padx=20, pady=10)

    # Table Columns
    columns = ("PID", "AT", "BT", "CT", "TAT", "WT")

    table = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        height=max(len(results), 1)   # fits all rows (max 20)
    )

    headers = {
        "PID": "Process",
        "AT": "Arrival Time",
        "BT": "Burst Time",
        "CT": "Completion Time",
        "TAT": "Turnaround Time",
        "WT": "Waiting Time"
    }

    for col in columns:
        table.heading(col, text=headers[col])
        table.column(col, anchor="center", width=120)

    # Insert Results
    for p in results:
        table.insert(
            "",
            "end",
            values=(
                p["PID"],
                p["AT"],
                p["BT"],
                p["CT"],
                p["TAT"],
                p["WT"]
            )
        )

    table.pack(fill="x", pady=10)

    # Calculate Averages
    n = len(results)

    if n > 0:
        avg_wt = sum(p["WT"] for p in results) / n
        avg_tat = sum(p["TAT"] for p in results) / n
    else:
        avg_wt = 0
        avg_tat = 0

    # Display Averages
    tk.Label(
        frame,
        text=f"Average WT: {avg_wt:.2f}   |   Average TAT: {avg_tat:.2f}",
        font=("Segoe UI", 12, "bold"),
        bg="#1E293B",
        fg="#38BDF8"
    ).pack(pady=10)

    return frame

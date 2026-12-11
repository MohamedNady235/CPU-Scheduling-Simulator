# ==========================================
# CPU Scheduling Simulator
# Input Handler
# Generate and Validate Processes
# ==========================================

import tkinter as tk


def generate_inputs(parent, count_entry, table_frame):

    # Clear previous inputs
    for widget in table_frame.winfo_children():
        widget.destroy()

    try:
        count = int(count_entry.get())

        if count < 1 or count > 20:
            raise ValueError

    except ValueError:
        # The GUI shows the error message
        raise ValueError("Enter a number between 1 and 20.")

    entries = []

    # Table Headers
    headers = ["Process", "Arrival Time", "Burst Time"]

    for col, header in enumerate(headers):

        tk.Label(
            table_frame,
            text=header,
            font=("Segoe UI", 11, "bold"),
            bg="#334155",
            fg="white",
            pady=10
        ).grid(row=0, column=col, sticky="nsew", padx=2)

        table_frame.grid_columnconfigure(col, weight=1)

    # Generate input rows
    for i in range(count):

        tk.Label(
            table_frame,
            text=f"P{i + 1}",
            bg="#1E293B",
            fg="white",
            font=("Segoe UI", 10)
        ).grid(row=i + 1, column=0, pady=7)

        arrival_entry = tk.Entry(
            table_frame,
            justify="center",
            font=("Segoe UI", 10)
        )

        arrival_entry.grid(
            row=i + 1,
            column=1,
            padx=10,
            pady=5,
            sticky="ew"
        )

        burst_entry = tk.Entry(
            table_frame,
            justify="center",
            font=("Segoe UI", 10)
        )

        burst_entry.grid(
            row=i + 1,
            column=2,
            padx=10,
            pady=5,
            sticky="ew"
        )

        entries.append({
            "PID": f"P{i + 1}",
            "AT": arrival_entry,
            "BT": burst_entry
        })

    return entries


def get_process_data(entries):

    processes = []

    for process in entries:

        try:
            at = int(process["AT"].get())
            bt = int(process["BT"].get())

        except ValueError:
            raise ValueError(
                f"Invalid values for {process['PID']}."
            )

        if at < 0:
            raise ValueError(
                f"Arrival Time of {process['PID']} cannot be negative."
            )

        if bt <= 0:
            raise ValueError(
                f"Burst Time of {process['PID']} must be greater than zero."
            )

        processes.append({
            "PID": process["PID"],
            "AT": at,
            "BT": bt
        })

    return processes

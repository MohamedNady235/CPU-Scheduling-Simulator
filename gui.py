# ==========================================
# CPU Scheduling Simulator
# GUI - Main Interface
# FCFS Scheduling
# ==========================================

import tkinter as tk
from tkinter import ttk, messagebox

from input_handler import generate_inputs, get_process_data
from fcfs import calculate_fcfs
from results import display_results
from gantt_chart import display_gantt


def create_window():

    # Main Window
    root = tk.Tk()
    root.title("CPU Scheduling Simulator")
    root.geometry("1100x850")
    root.minsize(900, 650)
    root.configure(bg="#0F172A")

    process_entries = []

    # ======================================
    # HEADER
    # ======================================

    header = tk.Frame(root, bg="#0F172A")
    header.pack(fill="x", pady=15)

    tk.Label(
        header,
        text="CPU SCHEDULING SIMULATOR",
        font=("Segoe UI", 25, "bold"),
        bg="#0F172A",
        fg="white"
    ).pack(pady=5)

    tk.Label(
        header,
        text="First Come First Served (FCFS)",
        font=("Segoe UI", 12),
        bg="#0F172A",
        fg="#38BDF8"
    ).pack()

    # ======================================
    # FOOTER (packed before the scroll area
    # so it always stays visible)
    # ======================================

    tk.Label(
        root,
        text="Operating Systems Project | FCFS Scheduling",
        bg="#0F172A",
        fg="#94A3B8",
        font=("Segoe UI", 9)
    ).pack(side="bottom", pady=5)

    # ======================================
    # SCROLLABLE AREA
    # ======================================

    container = tk.Frame(root, bg="#0F172A")
    container.pack(fill="both", expand=True)

    canvas = tk.Canvas(
        container,
        bg="#0F172A",
        highlightthickness=0
    )

    scrollbar = ttk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # ======================================
    # MAIN CONTAINER
    # ======================================

    main_frame = tk.Frame(canvas, bg="#1E293B")

    SIDE_MARGIN = 25

    window_id = canvas.create_window(
        (SIDE_MARGIN, 10),
        window=main_frame,
        anchor="nw"
    )

    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def on_canvas_configure(event):
        canvas.itemconfig(
            window_id,
            width=max(event.width - 2 * SIDE_MARGIN, 100)
        )

    main_frame.bind("<Configure>", on_frame_configure)
    canvas.bind("<Configure>", on_canvas_configure)

    # Mouse wheel scrolling (Windows / macOS / Linux)
    def on_mousewheel(event):
        if canvas.yview() == (0.0, 1.0):
            return  # nothing to scroll
        if event.num == 4:
            canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            canvas.yview_scroll(1, "units")
        else:
            canvas.yview_scroll(int(-event.delta / 120), "units")

    root.bind_all("<MouseWheel>", on_mousewheel)
    root.bind_all("<Button-4>", on_mousewheel)
    root.bind_all("<Button-5>", on_mousewheel)

    # ======================================
    # INPUT SECTION
    # ======================================

    input_frame = tk.Frame(main_frame, bg="#1E293B")
    input_frame.pack(fill="x", padx=15, pady=15)

    tk.Label(
        input_frame,
        text="Number of Processes:",
        font=("Segoe UI", 12, "bold"),
        bg="#1E293B",
        fg="white"
    ).pack(side="left")

    count_entry = tk.Entry(
        input_frame,
        width=10,
        justify="center",
        font=("Segoe UI", 12)
    )
    count_entry.pack(side="left", padx=10)

    # ======================================
    # PROCESS INPUT TABLE
    # ======================================

    table_frame = tk.Frame(
        main_frame,
        bg="#1E293B"
    )

    table_frame.pack(
        fill="x",
        padx=15
    )

    # ======================================
    # ACTION BUTTONS
    # ======================================

    buttons_frame = tk.Frame(
        main_frame,
        bg="#1E293B"
    )

    buttons_frame.pack(
        fill="x",
        padx=15,
        pady=15
    )

    # ======================================
    # RESULTS CONTAINER
    # ======================================

    results_frame = tk.Frame(
        main_frame,
        bg="#1E293B"
    )

    results_frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    # ======================================
    # GENERATE PROCESSES
    # ======================================

    def generate():

        nonlocal process_entries

        # Clear Old Results
        for widget in results_frame.winfo_children():
            widget.destroy()

        try:
            process_entries = generate_inputs(
                root,
                count_entry,
                table_frame
            )

        except ValueError as error:
            process_entries = []
            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

    # ======================================
    # CALCULATE FCFS
    # ======================================

    def calculate():

        if not process_entries:

            messagebox.showwarning(
                "Warning",
                "Please generate processes first."
            )
            return

        try:

            # Get Process Data
            processes = get_process_data(
                process_entries
            )

            # Calculate FCFS
            results = calculate_fcfs(
                processes
            )

            # Clear Previous Results
            for widget in results_frame.winfo_children():
                widget.destroy()

            # Display Results Table
            display_results(
                results_frame,
                results
            )

            # Display Gantt Chart
            display_gantt(results_frame, results)

            root.update_idletasks()

        except ValueError as error:

            messagebox.showerror(
                "Input Error",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Calculation Error",
                str(error)
            )

    # ======================================
    # RESET APPLICATION
    # ======================================

    def reset():

        nonlocal process_entries

        process_entries = []

        # Clear Number of Processes
        count_entry.delete(0, tk.END)

        # Clear Process Inputs
        for widget in table_frame.winfo_children():
            widget.destroy()

        # Clear Results
        for widget in results_frame.winfo_children():
            widget.destroy()

        canvas.yview_moveto(0)

    # ======================================
    # BUTTONS
    # ======================================

    tk.Button(
        input_frame,
        text="Generate Processes",
        bg="#3B82F6",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=15,
        pady=8,
        command=generate
    ).pack(side="left")

    tk.Button(
        buttons_frame,
        text="CALCULATE FCFS SCHEDULE",
        bg="#16A34A",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        relief="flat",
        padx=20,
        pady=12,
        command=calculate
    ).pack(side="left", padx=5)

    tk.Button(
        buttons_frame,
        text="RESET",
        bg="#DC2626",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        relief="flat",
        padx=30,
        pady=12,
        command=reset
    ).pack(side="left", padx=10)

    # ======================================
    # RUN APPLICATION
    # ======================================

    root.mainloop()


if __name__ == "__main__":
    create_window()

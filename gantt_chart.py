# ==========================================
# CPU Scheduling Simulator
# Gantt Chart - FCFS
# ==========================================

import tkinter as tk
from tkinter import ttk

BG = "#1E293B"
IDLE_COLOR = "#64748B"
COLORS = [
    "#10B981", "#F59E0B", "#8B5CF6", "#3B82F6", "#EC4899",
    "#06B6D4", "#EF4444", "#84CC16", "#F97316", "#14B8A6"
]

PAD = 20          # left/right padding inside the canvas
MIN_BLOCK = 40    # minimum width (px) of the smallest block
BAR_TOP = 15
BAR_BOTTOM = 65


def display_gantt(parent, results):

    frame = tk.LabelFrame(
        parent,
        text="Gantt Chart",
        font=("Segoe UI", 13, "bold"),
        bg=BG,
        fg="white",
        padx=15,
        pady=15
    )
    frame.pack(fill="x", padx=20, pady=15)

    if not results:
        tk.Label(
            frame,
            text="No scheduling data available",
            bg=BG,
            fg="white"
        ).pack()
        return frame

    # ---------- Build segments ----------
    ordered = sorted(results, key=lambda x: x["AT"])

    # Fixed color per process
    color_map = {
        p["PID"]: COLORS[i % len(COLORS)]
        for i, p in enumerate(ordered)
    }

    segments = []
    current_time = 0

    for p in ordered:
        start = max(current_time, p["AT"])
        end = start + p["BT"]

        if start > current_time:
            segments.append({
                "PID": "Idle",
                "start": current_time,
                "end": start
            })

        segments.append({
            "PID": p["PID"],
            "start": start,
            "end": end
        })

        current_time = end

    total_time = current_time
    min_duration = min(s["end"] - s["start"] for s in segments)

    # ---------- Canvas + horizontal scrollbar ----------
    canvas = tk.Canvas(
        frame,
        bg=BG,
        height=100,
        highlightthickness=0
    )
    canvas.pack(fill="x")

    xscroll = ttk.Scrollbar(
        frame,
        orient="horizontal",
        command=canvas.xview
    )
    canvas.configure(xscrollcommand=xscroll.set)

    def draw(event=None):
        canvas.delete("all")

        canvas_width = canvas.winfo_width()
        available = max(canvas_width - 2 * PAD, 100)

        # Scale so every block is at least MIN_BLOCK wide
        scale = max(available / total_time, MIN_BLOCK / min_duration)
        content_width = total_time * scale

        for seg in segments:
            x1 = PAD + seg["start"] * scale
            x2 = PAD + seg["end"] * scale

            color = (
                IDLE_COLOR if seg["PID"] == "Idle"
                else color_map[seg["PID"]]
            )

            canvas.create_rectangle(
                x1, BAR_TOP, x2, BAR_BOTTOM,
                fill=color,
                outline="#0F172A",
                width=2
            )

            font_size = 11 if (x2 - x1) >= 34 else 8

            canvas.create_text(
                (x1 + x2) / 2,
                (BAR_TOP + BAR_BOTTOM) / 2,
                text=seg["PID"],
                fill="white",
                font=("Segoe UI", font_size, "bold")
            )

            # Start time label
            canvas.create_text(
                x1, BAR_BOTTOM + 15,
                text=str(seg["start"]),
                fill="white",
                font=("Segoe UI", 10)
            )

        # Final time label
        canvas.create_text(
            PAD + content_width, BAR_BOTTOM + 15,
            text=str(total_time),
            fill="white",
            font=("Segoe UI", 10)
        )

        total_width = content_width + 2 * PAD
        canvas.configure(scrollregion=(0, 0, total_width, 100))

        # Show the horizontal scrollbar only when needed
        if total_width > canvas_width + 1:
            xscroll.pack(fill="x")
        else:
            xscroll.pack_forget()

    canvas.bind("<Configure>", draw)

    return frame

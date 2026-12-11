"""Native forms for supported calculator IDs; never import downloaded Python."""
import tkinter as tk
from tkinter import ttk
from .cctv import storage, poe, bandwidth, dori

FORMS = {
    "cctv_storage": (storage, [("Cameras",6),("Bitrate Mb/s",4),("Days",14),("Recording (%)",100),("Reserve (%)",20)], ["GB/day","TB","TB with reserve"]),
    "poe": (poe, [("Devices",6),("Maximum power (W)",8),("Reserve (%)",25)], ["Power (W)","Budget (W)"]),
    "bandwidth": (bandwidth, [("Cameras",6),("Bitrate Mb/s",4),("Reserve (%)",25)], ["Mb/s","Mb/s with reserve"]),
    "dori": (dori, [("Horizontal pixels",2560),("Scene width (m)",10)], ["px/m","Detection width (m)","Observation width (m)","Recognition width (m)","Identification width (m)"]),
}

def open_calculator(parent, module_id):
    fn, fields, labels = FORMS[module_id]
    window = tk.Toplevel(parent)
    window.title(module_id)
    frame = ttk.Frame(window, padding=24)
    frame.pack(fill="both", expand=True)
    inputs = []
    for i, (label, default) in enumerate(fields):
        ttk.Label(frame, text=label).grid(row=i,column=0,sticky="w",pady=4)
        entry = ttk.Entry(frame)
        entry.insert(0,str(default))
        entry.grid(row=i,column=1,padx=12,pady=4)
        inputs.append(entry)
    result = ttk.Label(frame, justify="left")
    def calculate():
        try:
            values = fn(*(float(e.get().replace(",", ".")) for e in inputs))
            if module_id == "dori":
                values = (values[0], *values[1])
            result.configure(text="\n".join(f"{label}: {value:.3f}" for label,value in zip(labels,values)))
        except (ValueError, OverflowError) as exc:
            result.configure(text=str(exc))
    ttk.Button(frame,text="Calculate",command=calculate).grid(row=len(fields),columnspan=2,pady=12)
    result.grid(row=len(fields)+1,columnspan=2,sticky="w")
    calculate()


def open_definition(parent, name, data):
    from .definitions import calculate as compute
    window = tk.Toplevel(parent)
    window.title(name)
    window.geometry("640x540")
    window.minsize(360, 260)
    outer = ttk.Frame(window, padding=12)
    outer.pack(fill="both", expand=True)
    canvas = tk.Canvas(outer, highlightthickness=0, background=ttk.Style(window).lookup("TFrame", "background") or window.cget("background"))
    scrollbar = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    frame = ttk.Frame(canvas, padding=12)
    frame_id = canvas.create_window((0,0), window=frame, anchor="nw")
    frame.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>", lambda event: canvas.itemconfigure(frame_id, width=event.width))
    frame.columnconfigure(1, weight=1)
    entries = {}
    for i, field in enumerate(data["fields"]):
        ttk.Label(frame, text=field["label"], wraplength=240).grid(row=i,column=0,sticky="w",pady=4)
        entry = ttk.Entry(frame)
        entry.insert(0,str(field["default"]))
        entry.grid(row=i,column=1,sticky="ew",padx=8,pady=4)
        entries[field["id"]] = entry
    result = ttk.Label(frame, justify="left", wraplength=300)
    def run():
        try:
            values = {key:float(entry.get().replace(",", ".")) for key,entry in entries.items()}
            rows = compute(data,values)
            result.configure(text="\n".join(f"{label}: {value:.6g}" for label,value in rows))
        except (ValueError, OverflowError) as exc:
            result.configure(text=str(exc))
    ttk.Button(frame,text="Calculate",command=run).grid(row=len(entries),columnspan=2,pady=12)
    result.grid(row=len(entries)+1,columnspan=2,sticky="w")
    run()

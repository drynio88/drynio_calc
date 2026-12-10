import tkinter as tk
from tkinter import ttk, font

def apply_theme(root, mode, native):
    style = ttk.Style(root)
    style.theme_use(native if mode == "system" else "clam")
    if mode != "system":
        bg, fg, field, selected = ("#202124", "#eeeeee", "#303236", "#4b5563") if mode == "dark" else ("#f5f5f5", "#202124", "#ffffff", "#d4dbe5")
        style.configure(".", background=bg, foreground=fg, fieldbackground=field, bordercolor=selected, troughcolor=bg)
        for name in ("TEntry", "Treeview"):
            style.configure(name, fieldbackground=field, foreground=fg, background=field)
        style.map("Treeview", background=[("selected",selected)], foreground=[("selected",fg)])
        for name in ("TButton", "TRadiobutton"):
            style.map(name, background=[("active",selected)], foreground=[("active",fg)])
    bg = style.lookup("TFrame","background") or root.cget("background")
    fixed = font.nametofont("TkFixedFont")
    style.configure("Terminal.TLabel", font=fixed)
    style.configure("Terminal.TButton", font=fixed, padding=8)
    style.configure("Treeview", font=fixed, rowheight=26)
    style.configure("Treeview.Heading", font=fixed)
    def refresh(widget):
        if isinstance(widget,(tk.Tk,tk.Toplevel,tk.Canvas)):
            widget.configure(background=bg)
        for child in widget.winfo_children():
            refresh(child)
    refresh(root)

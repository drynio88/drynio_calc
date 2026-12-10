"""Desktop shell; module installation is not enabled yet."""
import tkinter as tk
from threading import Thread
from queue import Queue, Empty
from .repository import fetch_catalog
from tkinter import ttk
from . import __version__
from .modules import discover, module_directory

PAGES = {
    "Pulpit": "Modular Engineering Toolkit",
    "Moje kalkulatory": "Nie zainstalowano jeszcze modułów.",
    "Repozytorium": "Brak opublikowanych modułów.",
    "Ustawienia": "Ustawienia aplikacji pojawią się w kolejnej wersji.",
}

def main():
    root = tk.Tk()
    root.title(f"DRYNIO_CALC {__version__}")
    root.geometry("1000x640")
    root.minsize(720, 440)
    root.configure(bg="#ffffff")
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", background="#ffffff")
    style.configure("TLabel", background="#ffffff", foreground="#171717")
    style.configure("TButton", padding=10)
    sidebar = tk.Frame(root, bg="#171717", width=230)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
    tk.Label(sidebar, text="DRYNIO_CALC", bg="#171717", fg="white",
             font=("TkFixedFont", 17, "bold"), pady=24).pack()
    body = ttk.Frame(root, padding=32)
    body.pack(side="left", fill="both", expand=True)
    heading = ttk.Label(body, font=("TkDefaultFont", 24, "bold"))
    heading.pack(anchor="w", pady=(0, 20))
    description = ttk.Label(body, wraplength=440)
    description.pack(anchor="w")
    results = Queue()
    request_id = 0
    def load_catalog(token):
        try:
            modules = fetch_catalog()
            message = '\n'.join(f'{m.name} — {m.version} ({m.category})' for m in modules) or PAGES['Repozytorium']
        except (OSError, ValueError) as exc:
            message = f'Nie można pobrać katalogu: {exc}'
        results.put((token, message))
    def poll():
        try:
            while True:
                token, message = results.get_nowait()
                if token == request_id:
                    description.configure(text=message)
        except Empty:
            pass
        root.after(100, poll)
    def show(page):
        nonlocal request_id
        request_id += 1
        heading.configure(text=page)
        if page == "Moje kalkulatory":
            try:
                modules, errors = discover(module_directory())
                lines = [f"{m.name} — {m.version} ({m.category})" for m in modules]
                lines.extend(errors)
                description.configure(text="\n".join(lines) or PAGES[page])
            except OSError as exc:
                description.configure(text=f"Błąd katalogu: {exc}")
        elif page == 'Repozytorium':
            description.configure(text='Pobieranie katalogu…')
            Thread(target=load_catalog, args=(request_id,), daemon=True).start()
        else:
            description.configure(text=PAGES[page])
    for page in PAGES:
        ttk.Button(sidebar, text=page, command=lambda p=page: show(p)).pack(fill="x", padx=12, pady=4)
    tk.Label(sidebar, text=f"v{__version__}", bg="#171717", fg="#cccccc").pack(side="bottom", pady=20)
    show("Pulpit")
    root.after(100, poll)
    root.mainloop()

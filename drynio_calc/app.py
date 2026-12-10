"""Desktop shell and module manager."""
import tkinter as tk
from threading import Thread
from queue import Queue, Empty
from .repository import fetch_catalog
from tkinter import ttk, messagebox
from .installer import download_install, remove
from .calculator_view import FORMS, open_calculator
from .grouping import group_entries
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
    busy = False
    current_page = "Pulpit"
    entries = []
    search = tk.StringVar()
    search_entry = ttk.Entry(body, textvariable=search)
    listing = ttk.Treeview(body, columns=("version",), selectmode="browse", height=12)
    listing.heading("#0", text="Kategoria / kalkulator")
    listing.heading("version", text="Wersja")
    listing.column("version", width=90, stretch=False)
    visible = {}
    def render():
        listing.delete(*listing.get_children())
        visible.clear()
        for category, items in group_entries(entries, search.get()):
            parent = listing.insert("", "end", text=category, open=True)
            for item in items:
                module = item[0]
                node = listing.insert(parent, "end", text=module.name, values=(module.version,))
                visible[node] = item
    search.trace_add("write", lambda *_: render())
    actions = ttk.Frame(body)
    def worker(token, operation):
        try:
            results.put((token, operation(), None))
        except Exception as exc:
            results.put((token, None, str(exc)))
    def start(operation):
        nonlocal busy
        if busy:
            return
        busy = True
        description.configure(text="Operacja w toku…")
        Thread(target=worker, args=(request_id, operation), daemon=True).start()
    def poll():
        nonlocal busy, entries
        try:
            token, data, error = results.get_nowait()
            busy = False
            if token == request_id:
                if error:
                    description.configure(text=error)
                elif data is None:
                    show(current_page)
                else:
                    entries = data
                    render()
                    description.configure(text="Wybierz moduł" if entries else PAGES[current_page])
        except Empty:
            pass
        root.after(100, poll)
    def selected():
        nodes = listing.selection()
        return visible.get(nodes[0]) if nodes else None
    def install_selected():
        item = selected()
        if item and not busy and current_page == "Repozytorium":
            start(lambda: download_install(module_directory(), *item))
    def remove_selected():
        item = selected()
        if item and not busy and current_page == "Moje kalkulatory":
            if messagebox.askyesno("Usuń", f"Usunąć {item[0].name}?"):
                start(lambda: remove(module_directory(), item[0].id))
    def open_selected():
        item = selected()
        if item and not busy and current_page == "Moje kalkulatory":
            if item[0].id in FORMS:
                open_calculator(root, item[0].id)
            else:
                messagebox.showinfo("Moduł", "Brak obsługi tego kalkulatora.")
    open_button = ttk.Button(actions, text="Otwórz", command=open_selected)
    install_button = ttk.Button(actions, text="Zainstaluj / Aktualizuj", command=install_selected)
    remove_button = ttk.Button(actions, text="Usuń", command=remove_selected)
    def show(page):
        nonlocal request_id, current_page, entries
        if busy:
            return
        request_id += 1
        current_page = page
        heading.configure(text=page)
        entries = []
        search.set("")
        render()
        search_entry.pack_forget()
        listing.pack_forget()
        actions.pack_forget()
        install_button.pack_forget()
        remove_button.pack_forget()
        open_button.pack_forget()
        description.configure(text=PAGES[page])
        if page in ("Repozytorium", "Moje kalkulatory"):
            search_entry.pack(fill="x", pady=(12, 0))
            listing.pack(fill="both", expand=True, pady=12)
            actions.pack(fill="x")
            if page == "Repozytorium":
                install_button.pack(side="left")
                start(lambda: fetch_catalog(packages=True))
            else:
                open_button.pack(side="left")
                remove_button.pack(side="left")
                try:
                    modules, errors = discover(module_directory())
                    entries = [(m, None) for m in modules]
                    render()
                    description.configure(text="; ".join(errors) or ("Wybierz moduł" if entries else PAGES[page]))
                except OSError as exc:
                    description.configure(text=str(exc))
    for page in PAGES:
        ttk.Button(sidebar, text=page, command=lambda p=page: show(p)).pack(fill="x", padx=12, pady=4)
    tk.Label(sidebar, text=f"v{__version__}", bg="#171717", fg="#cccccc").pack(side="bottom", pady=20)
    show("Pulpit")
    root.after(100, poll)
    root.mainloop()

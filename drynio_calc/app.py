"""Desktop shell and module manager."""
import tkinter as tk
from tkinter import font
from threading import Thread
from queue import Queue, Empty
from .repository import fetch_catalog
from tkinter import ttk, messagebox
from .installer import download_install, remove, recover
from .calculator_view import FORMS, open_calculator, open_definition
from .definitions import load_installed
from .grouping import group_entries
from .preferences import load_theme, save_theme, preferences_path
from .themes import apply_theme
from . import __version__
from .modules import discover, module_directory

PAGES = {
    "Pulpit": "Modular Engineering Toolkit",
    "Moje kalkulatory": "Nie zainstalowano jeszcze modułów.",
    "Repozytorium": "Brak opublikowanych modułów.",
    "Ustawienia": "Wybierz wygląd aplikacji.",
}

def main():
    root = tk.Tk()
    root.title(f"DRYNIO_CALC {__version__}")
    root.geometry("1000x640")
    root.minsize(720, 440)
    style = ttk.Style(root)
    native = style.theme_use()
    theme = tk.StringVar(value=load_theme(preferences_path()))
    apply_theme(root, theme.get(), native)
    fixed = font.nametofont("TkFixedFont")
    style.configure("Terminal.TLabel", font=fixed)
    style.configure("Terminal.TButton", font=fixed, padding=8)
    style.configure("Treeview", font=fixed, rowheight=26)
    style.configure("Treeview.Heading", font=fixed)
    sidebar = ttk.Frame(root, width=230)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
    ttk.Label(sidebar, text="DRYNIO_", font=(fixed.actual("family"), 19, "bold")).pack(pady=(24, 4))
    ttk.Label(sidebar, text="ENGINEERING TOOLKIT", style="Terminal.TLabel").pack()
    ttk.Label(sidebar, text="----------------------", style="Terminal.TLabel").pack(pady=12)
    body = ttk.Frame(root, padding=24)
    body.pack(side="left", fill="both", expand=True)
    heading = ttk.Label(body, font=(fixed.actual("family"), 20, "bold"))
    heading.pack(anchor="w", pady=(0, 8))
    rule = ttk.Label(body, style="Terminal.TLabel")
    rule.pack(fill="x", pady=(0, 12))
    rule.bind("<Configure>", lambda event: rule.configure(text="-" * max(1, event.width // max(1, fixed.measure("-")))))
    description = ttk.Label(body, wraplength=440)
    description.pack(anchor="w")
    settings = ttk.Frame(body)
    def change_theme():
        try:
            save_theme(preferences_path(), theme.get())
            apply_theme(root, theme.get(), native)
        except (OSError, ValueError, tk.TclError) as exc:
            messagebox.showerror("Ustawienia", str(exc))
    for value, label in (("system","Systemowy"),("light","Jasny"),("dark","Ciemny")):
        ttk.Radiobutton(settings, text=label, value=value, variable=theme, command=change_theme).pack(anchor="w", pady=6)
    results = Queue()
    request_id = 0
    busy = False
    current_page = "Pulpit"
    entries = []
    search = tk.StringVar()
    search_entry = ttk.Entry(body, textvariable=search)
    listing = ttk.Treeview(body, columns=("version","status"), selectmode="browse", height=12)
    listing.heading("#0", text="Kategoria / kalkulator")
    listing.heading("version", text="Wersja")
    listing.column("version", width=90, stretch=False)
    listing.heading("status", text="Status")
    listing.column("status", width=140, stretch=False)
    details = ttk.Label(body, wraplength=480, justify="left")
    installed = {}
    visible = {}
    def status(module):
        local = installed.get(module.id)
        if local is None:
            return "Not installed"
        if tuple(map(int, local.version.split("."))) < tuple(map(int, module.version.split("."))):
            return "Update available"
        return "Installed"
    descriptions = {
        "cctv_storage": "Estimate recording storage requirements from camera count, bitrate, retention period and recording duty cycle.",
        "poe": "Calculate the total PoE power demand and recommended switch power budget.",
        "bandwidth": "Estimate aggregate camera network bandwidth, including a configurable safety margin.",
        "dori": "Estimate pixel density and maximum scene widths for detection, observation, recognition and identification.",
    }
    def render():
        listing.delete(*listing.get_children())
        visible.clear()
        details.configure(text="")
        for category, items in group_entries(entries, search.get()):
            parent = listing.insert("", "end", text=category, open=True)
            for item in items:
                module = item[0]
                node = listing.insert(parent, "end", text=module.name, values=(module.version, status(module) if current_page == "Repozytorium" else "Installed"))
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
    def describe(event=None):
        item = selected()
        details.configure(text=descriptions.get(item[0].id, item[0].description) if item else "")
    listing.bind("<<TreeviewSelect>>", describe)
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
        if item and not busy and (current_page == "Moje kalkulatory" or (current_page == "Repozytorium" and item[0].id in installed)):
            try:
                data = load_installed(module_directory(), item[0].id)
                if data is not None:
                    open_definition(root, item[0].name, data)
                elif item[0].id in FORMS:
                    open_calculator(root, item[0].id)
                else:
                    messagebox.showinfo("Moduł", "Brak obsługi tego kalkulatora.")
            except (OSError, ValueError) as exc:
                messagebox.showerror("Moduł", str(exc))
    def double_click(event):
        node = listing.identify_row(event.y)
        if node in visible:
            listing.selection_set(node)
            open_selected()
    listing.bind("<Double-1>", double_click)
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
        details.pack_forget()
        settings.pack_forget()
        search_entry.pack_forget()
        listing.pack_forget()
        actions.pack_forget()
        install_button.pack_forget()
        remove_button.pack_forget()
        open_button.pack_forget()
        description.configure(text=PAGES[page])
        if page == "Ustawienia":
            settings.pack(anchor="w", pady=12)
        if page in ("Repozytorium", "Moje kalkulatory"):
            search_entry.pack(fill="x", pady=(12, 0))
            listing.pack(fill="both", expand=True, pady=12)
            details.pack(fill="x", pady=(0,12))
            actions.pack(fill="x")
            installed.clear()
            try:
                local, _ = discover(module_directory())
                installed.update((m.id,m) for m in local)
            except (OSError, ValueError):
                pass
            if page == "Repozytorium":
                install_button.pack(side="left")
                start(lambda: fetch_catalog(packages=True))
            else:
                open_button.pack(side="left")
                remove_button.pack(side="left")
                try:
                    recover(module_directory())
                    modules, errors = discover(module_directory())
                    entries = [(m, None) for m in modules]
                    render()
                    description.configure(text="; ".join(errors) or ("Wybierz moduł" if entries else PAGES[page]))
                except (OSError, ValueError) as exc:
                    description.configure(text=str(exc))
    for page in PAGES:
        ttk.Button(sidebar, text="[ " + page + " ]", style="Terminal.TButton", command=lambda p=page: show(p)).pack(fill="x", padx=12, pady=4)
    ttk.Label(sidebar, text=f"v{__version__} // READY", style="Terminal.TLabel").pack(side="bottom", pady=20)
    show("Pulpit")
    root.after(100, poll)
    root.mainloop()

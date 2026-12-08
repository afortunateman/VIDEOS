"""Small Tkinter window to connect to the dashboard and manage clients."""
from __future__ import annotations

import csv
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk

from . import autostart, secrets
from .config import Client, Settings, load_clients, normalise_pan, save_clients
from .uploader import Server


class ClientDialog(simpledialog.Dialog):
    def __init__(self, parent, client: Client | None = None):
        self.client = client
        self.result_data = None
        super().__init__(parent, "Edit client" if client else "Add client")

    def body(self, f):
        ttk.Label(f, text="PAN").grid(row=0, column=0, sticky="w", pady=3)
        ttk.Label(f, text="Name").grid(row=1, column=0, sticky="w", pady=3)
        ttk.Label(f, text="e-Filing password").grid(row=2, column=0, sticky="w", pady=3)
        self.pan = ttk.Entry(f, width=24)
        self.name = ttk.Entry(f, width=36)
        self.pwd = ttk.Entry(f, width=24, show="•")
        self.pan.grid(row=0, column=1, sticky="w"); self.name.grid(row=1, column=1, sticky="w")
        self.pwd.grid(row=2, column=1, sticky="w")
        if self.client:
            self.pan.insert(0, self.client.pan); self.pan.config(state="disabled")
            self.name.insert(0, self.client.name)
            ttk.Label(f, text="Leave the password empty to keep the saved one.", foreground="#666").grid(
                row=3, column=0, columnspan=2, sticky="w")
        return self.name if self.client else self.pan

    def validate(self):
        try:
            pan = self.client.pan if self.client else normalise_pan(self.pan.get())
        except ValueError as e:
            messagebox.showerror("PAN", str(e), parent=self); return False
        if not self.client and not self.pwd.get():
            messagebox.showerror("Password", "Enter the client's e-Filing password", parent=self); return False
        self.result_data = (pan, self.name.get().strip(), self.pwd.get())
        return True


class App:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("IT Notice Helper")
        root.geometry("760x560")
        self.settings = Settings.load()
        pad = {"padx": 10, "pady": 6}

        conn = ttk.LabelFrame(root, text="Connect to your dashboard")
        conn.pack(fill="x", **pad)
        ttk.Label(conn, text="Server address").grid(row=0, column=0, sticky="w", padx=6, pady=4)
        ttk.Label(conn, text="API key").grid(row=1, column=0, sticky="w", padx=6, pady=4)
        self.server = ttk.Entry(conn, width=50); self.server.insert(0, self.settings.server_url)
        self.key = ttk.Entry(conn, width=50, show="•")
        self.server.grid(row=0, column=1, sticky="w"); self.key.grid(row=1, column=1, sticky="w")
        ttk.Label(conn, text="(saved; paste a new one to replace)" if secrets.get_secret("api_key") else "",
                  foreground="#666").grid(row=1, column=2, sticky="w")
        ttk.Button(conn, text="Save & test", command=self.save_conn).grid(row=0, column=2, padx=6)

        cl = ttk.LabelFrame(root, text="Clients (passwords stay on this PC, in Windows Credential Manager)")
        cl.pack(fill="both", expand=True, **pad)
        self.tree = ttk.Treeview(cl, columns=("pan", "name", "pwd", "on"), show="headings", height=12)
        for col, label, w in (("pan", "PAN", 110), ("name", "Name", 300), ("pwd", "Password", 90), ("on", "Sync", 60)):
            self.tree.heading(col, text=label); self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=6, pady=6)
        self.tree.bind("<Double-1>", lambda e: self.edit())
        bar = ttk.Frame(cl); bar.pack(fill="x", padx=6, pady=(0, 6))
        for text, cmd in (("Add", self.add), ("Edit", self.edit), ("Remove", self.remove),
                          ("Pause / resume", self.toggle), ("Import CSV…", self.import_csv),
                          ("Sync selected (show browser)", self.sync_selected)):
            ttk.Button(bar, text=text, command=cmd).pack(side="left", padx=3)

        opts = ttk.LabelFrame(root, text="Schedule")
        opts.pack(fill="x", **pad)
        ttk.Label(opts, text="Sync at (24h, comma separated)").pack(side="left", padx=6, pady=4)
        self.times = ttk.Entry(opts, width=20); self.times.insert(0, ", ".join(self.settings.sync_times))
        self.times.pack(side="left")
        self.auto = tk.BooleanVar(value=autostart.installed())
        ttk.Checkbutton(opts, text="Start with Windows", variable=self.auto).pack(side="left", padx=12)
        ttk.Button(opts, text="Save", command=self.save_opts).pack(side="left")
        self.status = ttk.Label(root, text="", foreground="#666"); self.status.pack(fill="x", padx=12, pady=(0, 8))
        self.refresh()

    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        for c in load_clients():
            self.tree.insert("", "end", iid=c.pan, values=(c.pan, c.name, "saved" if secrets.get_password(c.pan)
                                                           else "MISSING", "yes" if c.enabled else "paused"))

    def selected(self) -> str | None:
        sel = self.tree.selection()
        return sel[0] if sel else None

    def save_conn(self):
        self.settings.server_url = self.server.get().strip().rstrip("/")
        self.settings.save()
        if self.key.get().strip():
            secrets.set_secret("api_key", self.key.get().strip())
            self.key.delete(0, "end")
        try:
            info = Server(self.settings.server_url).ping()
            messagebox.showinfo("Connected", f"Connected to {info['firm']}'s dashboard.")
        except Exception as e:
            messagebox.showerror("Could not connect", str(e))

    def add(self):
        d = ClientDialog(self.root)
        if d.result_data:
            pan, name, pwd = d.result_data
            clients = [c for c in load_clients() if c.pan != pan] + [Client(pan, name)]
            secrets.set_password(pan, pwd); save_clients(clients); self.refresh()

    def edit(self):
        pan = self.selected()
        if not pan:
            return
        clients = load_clients()
        c = next(c for c in clients if c.pan == pan)
        d = ClientDialog(self.root, c)
        if d.result_data:
            _, c.name, pwd = d.result_data
            if pwd:
                secrets.set_password(pan, pwd); secrets.clear_session(pan)
            save_clients(clients); self.refresh()

    def remove(self):
        pan = self.selected()
        if pan and messagebox.askyesno("Remove", f"Remove {pan} and delete its saved password?"):
            save_clients([c for c in load_clients() if c.pan != pan])
            secrets.delete_password(pan); secrets.clear_session(pan); self.refresh()

    def toggle(self):
        pan = self.selected()
        if pan:
            clients = load_clients()
            for c in clients:
                if c.pan == pan:
                    c.enabled = not c.enabled
            save_clients(clients); self.refresh()

    def import_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not path:
            return
        added, bad = import_clients_csv(path)
        self.refresh()
        messagebox.showinfo("Import", f"Imported {added} client(s)." + (f"\nSkipped: {', '.join(bad)}" if bad else "")
                            + "\n\nDelete the CSV now: it has passwords in plain text.")

    def sync_selected(self):
        pan = self.selected()
        if not pan:
            messagebox.showinfo("Sync", "Select a client first"); return
        from .runner import run_sync
        self.status.config(text=f"Syncing {pan}… a browser window will open.")

        def work():
            try:
                s = run_sync(only_pan=pan, show_browser=True,
                             progress=lambda m: self.root.after(0, self.status.config, {"text": m}))
                msg = "Done" if s["ok"] else f"Problem: {s['failed']}"
            except Exception as e:
                msg = f"Failed: {e}"
            self.root.after(0, self.status.config, {"text": msg})
        threading.Thread(target=work, daemon=True).start()

    def save_opts(self):
        self.settings.sync_times = [t.strip() for t in self.times.get().split(",") if t.strip()]
        self.settings.save()
        if self.auto.get() != autostart.installed():
            (autostart.install if self.auto.get() else autostart.uninstall)()
        self.status.config(text="Saved")


def import_clients_csv(path: str) -> tuple[int, list[str]]:
    """CSV with header pan,name,password."""
    clients = {c.pan: c for c in load_clients()}
    added, bad = 0, []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            row = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            try:
                pan = normalise_pan(row.get("pan", ""))
            except ValueError:
                bad.append(row.get("pan", "?")); continue
            if not row.get("password"):
                bad.append(pan); continue
            clients[pan] = Client(pan, row.get("name", ""))
            secrets.set_password(pan, row["password"])
            added += 1
    save_clients(list(clients.values()))
    return added, bad


def main() -> None:
    root = tk.Tk()
    App(root)
    root.mainloop()

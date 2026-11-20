import sqlite3
import tkinter as tk
from contextlib import closing
from pathlib import Path
from tkinter import messagebox, ttk

from work.homework5.homework5 import TangentApp, calculate_tangent


class HistoryApp(ttk.Frame):
    def __init__(self, parent, database):
        super().__init__(parent)
        self.database = database
        self.database.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY,
                function TEXT NOT NULL,
                x REAL NOT NULL,
                y REAL NOT NULL,
                slope REAL NOT NULL
            )
        """)

        self.tangent = TangentApp(self)
        self.tangent.pack(fill="both", expand=True)
        history = ttk.Frame(self, padding=(12, 0, 12, 12))
        history.pack(fill="x")
        buttons = ttk.Frame(history)
        buttons.pack(fill="x", pady=(0, 6))
        ttk.Button(buttons, text="Сохранить в историю", command=self.save).pack(side="left")
        ttk.Button(buttons, text="Открыть выбранное", command=self.open_selected).pack(
            side="left", padx=8,
        )

        columns = {"function": "Функция", "x": "x₀", "y": "f(x₀)", "slope": "f′(x₀)"}
        self.table = ttk.Treeview(history, columns=tuple(columns), show="headings",
                                  selectmode="browse", height=5)
        for column, title in columns.items():
            self.table.heading(column, text=title)
            self.table.column(column, width=110, anchor="center")
        scrollbar = ttk.Scrollbar(history, orient="vertical", command=self.table.yview)
        self.table.config(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.table.pack(fill="x", expand=True)
        self.table.bind("<Double-1>", self.open_selected)
        self.show_history()

    def show_history(self):
        self.table.delete(*self.table.get_children())
        rows = self.database.execute("SELECT function, x, y, slope FROM history ORDER BY id DESC")
        for function, x, y, slope in rows:
            self.table.insert("", "end", values=(function, f"{x:g}", f"{y:g}", f"{slope:g}"))

    def save(self):
        function, x = self.tangent.function.get(), self.tangent.point.get()
        y, slope = calculate_tangent(function, x)
        try:
            with self.database:
                self.database.execute(
                    "INSERT INTO history (function, x, y, slope) VALUES (?, ?, ?, ?)",
                    (function, x, y, slope),
                )
        except sqlite3.Error as error:
            messagebox.showerror("Ошибка записи", str(error), parent=self)
            return
        self.show_history()

    def open_selected(self, _event=None):
        selected = self.table.selection()
        if selected:
            function, x, _, _ = self.table.item(selected[0], "values")
            self.tangent.function.set(function)
            self.tangent.point.set(float(x))
            self.tangent.draw()


def main():
    root = tk.Tk()
    root.title("ДЗ №6 — История касательных")
    root.minsize(480, 520)
    path = Path(__file__).with_name("history.sqlite3")
    try:
        with closing(sqlite3.connect(path)) as database:
            HistoryApp(root, database).pack(fill="both", expand=True)
            root.mainloop()
    except sqlite3.Error as error:
        messagebox.showerror("Ошибка базы данных", str(error), parent=root)
        root.destroy()


if __name__ == "__main__":
    main()

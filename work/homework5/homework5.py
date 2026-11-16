import tkinter as tk
from tkinter import ttk


FUNCTIONS = {
    "x²": (lambda x: x**2, lambda x: 2 * x),
    "x³": (lambda x: x**3, lambda x: 3 * x**2),
    "2x + 1": (lambda x: 2 * x + 1, lambda x: 2),
}
X_LIMIT = 3


def calculate_tangent(function_name, x):
    function, derivative = FUNCTIONS[function_name]
    return function(x), derivative(x)


class TangentApp(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=12)
        self.function = tk.StringVar(value="x²")
        self.point = tk.DoubleVar(value=1)

        controls = ttk.Frame(self)
        controls.pack(fill="x")
        ttk.Label(controls, text="f(x)").pack(side="left", padx=(0, 6))
        choice = ttk.Combobox(
            controls, textvariable=self.function, values=tuple(FUNCTIONS),
            state="readonly", width=12,
        )
        choice.pack(side="left")
        choice.bind("<<ComboboxSelected>>", self.draw)
        tk.Scale(
            controls, label="Точка x₀", variable=self.point, from_=-X_LIMIT,
            to=X_LIMIT, resolution=0.1, orient="horizontal", length=260,
            command=self.draw,
        ).pack(side="left", padx=12)

        self.result = ttk.Label(self)
        self.result.pack(anchor="w", pady=8)
        self.canvas = tk.Canvas(self, width=600, height=320, background="white",
                                highlightthickness=1, highlightbackground="#d1d5db")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.draw)
        ttk.Label(self, text="Сплошная линия — функция. Пунктир — касательная.").pack(
            anchor="w", pady=(6, 0),
        )

    def draw(self, _event=None):
        name, x0 = self.function.get(), self.point.get()
        y0, slope = calculate_tangent(name, x0)
        self.result.config(text=f"f({x0:g}) = {y0:g}   |   f′({x0:g}) = {slope:g}")

        function, _ = FUNCTIONS[name]
        xs = [i / 20 for i in range(-20 * X_LIMIT, 20 * X_LIMIT + 1)]
        ys = [function(x) for x in xs]
        left_y = y0 + slope * (-X_LIMIT - x0)
        right_y = y0 + slope * (X_LIMIT - x0)

        canvas = self.canvas
        canvas.delete("all")
        center_x, center_y = canvas.winfo_width() / 2, canvas.winfo_height() / 2
        x_scale = max(1, center_x - 24) / X_LIMIT
        y_limit = max(1, max(map(abs, ys)), abs(left_y), abs(right_y))
        y_scale = max(1, center_y - 24) / y_limit

        def pixel(x, y):
            return center_x + x * x_scale, center_y - y * y_scale

        canvas.create_line(*pixel(-X_LIMIT, 0), *pixel(X_LIMIT, 0), fill="#6b7280")
        canvas.create_line(*pixel(0, -y_limit), *pixel(0, y_limit), fill="#6b7280")
        for x in range(-X_LIMIT, X_LIMIT + 1):
            px, py = pixel(x, 0)
            canvas.create_line(px, py - 3, px, py + 3, fill="#6b7280")
            canvas.create_text(px, py + 12, text=str(x), fill="#374151")

        points = [coordinate for x, y in zip(xs, ys) for coordinate in pixel(x, y)]
        canvas.create_line(*points, fill="#1d4ed8", width=2)
        canvas.create_line(*pixel(-X_LIMIT, left_y), *pixel(X_LIMIT, right_y),
                           fill="#b91c1c", width=2, dash=(6, 4))
        px, py = pixel(x0, y0)
        canvas.create_oval(px - 4, py - 4, px + 4, py + 4, fill="#b91c1c", outline="white")


def main():
    root = tk.Tk()
    root.title("ДЗ №5 — Касательная")
    root.minsize(480, 340)
    TangentApp(root).pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()

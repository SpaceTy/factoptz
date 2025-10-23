import tkinter as tk


class GridGUI:
    def __init__(self, width: int, height: int, cell_size: int = 40, title: str = "Grid") -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size

        # Dark theme
        self.bg = "#111315"
        self.cell_bg = "#1e1e1e"
        self.grid_color = "#2b2f36"
        self.fg = "#e6e6e6"

        self.root = tk.Tk()
        self.root.title(title)
        self.root.configure(bg=self.bg)
        self.root.resizable(False, False)

        w = self.width * self.cell_size
        h = self.height * self.cell_size
        self.canvas = tk.Canvas(self.root, width=w, height=h, bg=self.bg, highlightthickness=0)
        self.canvas.pack()

        # Pre-draw cells and keep text ids for quick updates
        self._text_ids = [[None for _ in range(self.width)] for _ in range(self.height)]
        font_size = max(10, int(self.cell_size * 0.45))
        self._font = ("TkDefaultFont", font_size)

        for y in range(self.height):
            for x in range(self.width):
                x0 = x * self.cell_size
                y0 = y * self.cell_size
                x1 = x0 + self.cell_size
                y1 = y0 + self.cell_size
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=self.cell_bg, outline=self.grid_color)
                text_id = self.canvas.create_text((x0 + x1) // 2, (y0 + y1) // 2, text="", fill=self.fg, font=self._font)
                self._text_ids[y][x] = text_id

    def set_cell(self, x: int, y: int, value) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.canvas.itemconfigure(self._text_ids[y][x], text=str(value))
            self.root.update_idletasks()

    def run(self) -> None:
        self.root.mainloop()

    # schedule helpers
    def after(self, delay_ms: int, func, *args):
        return self.root.after(delay_ms, func, *args)

    def every(self, interval_ms: int, func, *args):
        def _tick():
            func(*args)
            self.root.after(interval_ms, _tick)
        return self.root.after(interval_ms, _tick)

    def stop(self) -> None:
        self.root.quit()


__all__ = ["GridGUI"]



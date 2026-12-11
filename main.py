
import tkinter as tk
from tkinter import messagebox
import random

# Pond Bank Erosion Tiles
# Python Tkinter Project

ROWS = 7
COLS = 10
TILE_SIZE = 55

SECURE = "secure"
LOOSE = "loose"
LOST = "lost"

COLORS = {
    SECURE: "#72B7D5",
    LOOSE: "#FFB347",
    LOST: "#263238"
}


class PondBankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pond Bank Erosion Tiles")
        self.root.geometry("750x650")
        self.root.configure(bg="#EAF6F6")

        self.bank = []
        self.lost_count = 0
        self.animating = False
        self.ripple_radius = 0

        self.create_interface()
        self.initialize_bank()
        self.draw_bank()

    def create_interface(self):
        title = tk.Label(
            self.root,
            text="POND BANK EROSION SIMULATOR",
            font=("Arial", 18, "bold"),
            bg="#EAF6F6",
            fg="#145374"
        )
        title.pack(pady=15)

        description = tk.Label(
            self.root,
            text="Click shoreline tiles to change their condition",
            font=("Arial", 11),
            bg="#EAF6F6"
        )
        description.pack()

        self.canvas = tk.Canvas(
            self.root,
            width=COLS * TILE_SIZE,
            height=ROWS * TILE_SIZE,
            bg="#BDE9F5",
            highlightthickness=2,
            highlightbackground="#145374"
        )
        self.canvas.pack(pady=20)

        self.canvas.bind("<Button-1>", self.select_tile)

        controls = tk.Frame(self.root, bg="#EAF6F6")
        controls.pack(pady=10)

        tk.Button(
            controls,
            text="Start Ripple",
            command=self.start_ripple,
            bg="#168AAD",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            controls,
            text="Reset Pond",
            command=self.reset_pond,
            bg="#52B69A",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15
        ).grid(row=0, column=1, padx=8)

        self.counter = tk.Label(
            self.root,
            text="Lost Tiles: 0",
            font=("Arial", 15, "bold"),
            bg="#EAF6F6",
            fg="#D62828"
        )
        self.counter.pack(pady=10)

        legend = tk.Label(
            self.root,
            text="Blue = Secure   Orange = Loose   Dark = Lost",
            font=("Arial", 11),
            bg="#EAF6F6"
        )
        legend.pack(pady=5)

        self.status = tk.Label(
            self.root,
            text="Ready to simulate pond erosion.",
            font=("Arial", 10),
            bg="#EAF6F6"
        )
        self.status.pack(pady=5)

    def initialize_bank(self):
        self.bank = []

        for row in range(ROWS):
            current_row = []

            for col in range(COLS):
                if row == 0:
                    state = (
                        LOOSE if random.random() < 0.35
                        else SECURE
                    )
                else:
                    state = SECURE

                current_row.append(state)

            self.bank.append(current_row)

        self.lost_count = 0
        self.update_counter()

    def draw_bank(self):
        self.canvas.delete("all")

        for row in range(ROWS):
            for col in range(COLS):

                x1 = col * TILE_SIZE
                y1 = row * TILE_SIZE
                x2 = x1 + TILE_SIZE
                y2 = y1 + TILE_SIZE

                state = self.bank[row][col]

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=COLORS[state],
                    outline="white",
                    width=2
                )

                if state == LOOSE:
                    self.canvas.create_text(
                        x1 + TILE_SIZE / 2,
                        y1 + TILE_SIZE / 2,
                        text="!",
                        font=("Arial", 18, "bold"),
                        fill="#7F2704"
                    )

                elif state == LOST:
                    self.canvas.create_text(
                        x1 + TILE_SIZE / 2,
                        y1 + TILE_SIZE / 2,
                        text="X",
                        font=("Arial", 18, "bold"),
                        fill="white"
                    )

    def select_tile(self, event):
        if self.animating:
            return

        col = event.x // TILE_SIZE
        row = event.y // TILE_SIZE

        if row >= ROWS or col >= COLS:
            return

        state = self.bank[row][col]

        if state == LOST:
            self.status.config(
                text="This tile has already been lost."
            )
            return

        if state == SECURE:
            self.bank[row][col] = LOOSE
            self.status.config(text="Tile marked as loose.")

        else:
            self.bank[row][col] = SECURE
            self.status.config(text="Tile secured.")

        self.draw_bank()

    def start_ripple(self):
        if self.animating:
            return

        self.animating = True
        self.ripple_radius = 5
        self.status.config(text="Ripple moving through the pond...")

        self.animate_ripple()

    def animate_ripple(self):
        self.canvas.delete("ripple")

        center_x = (COLS * TILE_SIZE) / 2
        center_y = ROWS * TILE_SIZE - 20

        self.canvas.create_oval(
            center_x - self.ripple_radius,
            center_y - self.ripple_radius,
            center_x + self.ripple_radius,
            center_y + self.ripple_radius,
            outline="#FFFFFF",
            width=3,
            tags="ripple"
        )

        self.ripple_radius += 20

        if self.ripple_radius < 300:
            self.root.after(60, self.animate_ripple)
        else:
            self.canvas.delete("ripple")
            self.apply_erosion()

    def apply_erosion(self):
        lost_this_round = 0

        # Loose tiles along the shoreline may be eroded.
        for col in range(COLS):
            if self.bank[0][col] == LOOSE:
                if random.random() < 0.65:
                    self.bank[0][col] = LOST
                    lost_this_round += 1

        self.lost_count += lost_this_round

        self.draw_bank()
        self.update_counter()

        self.animating = False

        self.status.config(
            text=f"Ripple complete! {lost_this_round} tiles lost."
        )

        if self.lost_count >= COLS:
            messagebox.showinfo(
                "Pond Erosion",
                "All shoreline tiles have been lost!"
            )

    def update_counter(self):
        self.counter.config(
            text=f"Lost Tiles: {self.lost_count}"
        )

    def reset_pond(self):
        if self.animating:
            return

        self.initialize_bank()
        self.draw_bank()

        self.status.config(
            text="Pond reset successfully."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = PondBankApp(root)
    root.mainloop()

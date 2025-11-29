'main'

import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Wordle")
    root.geometry("500x500")  # starting size

    entries = []

    # Frame for grid
    grid_frame = tk.Frame(root)
    grid_frame.grid(row=0, column=0, sticky="nsew")
    grid_frame.grid_rowconfigure(tuple(range(5)), weight=1)
    grid_frame.grid_columnconfigure(tuple(range(5)), weight=1)

    # Make root expand rows/columns
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    def start_game():
        nonlocal entries
        # הסר כפתור Play
        play_btn.destroy()

        # Clear old entries if any
        for row in entries:
            for e in row:
                e.destroy()
        entries = []

        # Create 5x5 grid
        for i in range(5):
            row_entries = []
            for j in range(5):
                e = tk.Entry(grid_frame, font=("Helvetica", 24), justify='center')
                e.grid(row=i, column=j, sticky="nsew", padx=2, pady=2)
                if i != 0:  # only first row editable
                    e.config(state="disabled")
                row_entries.append(e)
            entries.append(row_entries)

    play_btn = tk.Button(root, text="Play", command=start_game, font=("Helvetica", 24, "bold"), width = 10, height=2)
    play_btn.place(relx=0.5, rely=0.9, anchor="center")

    root.mainloop()

if __name__ == "__main__":
    main()

import tkinter as tk
from tkinter import messagebox
import sys

# Element data for the complete periodic table with layout information and types
sys.path.append(r"D:\TechPorjectAllFiles 2025\Chem-Formula-Pro\reactions.py")
from elements import ELEMENTS

# Reaction dictionary
sys.path.append(r"D:\TechPorjectAllFiles 2025\Chem-Formula-Pro\reactions.py")
from reactions import REACTIONS

# Information dictionary
sys.path.append(r"D:\TechPorjectAllFiles 2025\Chem-Formula-Pro\information.py")
from information import INFORMATION

class PeriodicTableApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x700")
        self.root.title("Periodic Table Reaction Finder")
        self.root.configure(bg="#f0f8ff")  # Light blue background

        # Create a canvas to allow scrolling
        self.canvas = tk.Canvas(self.root, bg="#f0f8ff")
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Add a vertical scrollbar to the canvas
        self.scrollbar = tk.Scrollbar(self.root, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configure the canvas to work with the scrollbar
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        # Create a frame inside the canvas to contain the main content
        self.main_frame = tk.Frame(self.canvas, bg="#f0f8ff")
        self.canvas.create_window((0, 0), window=self.main_frame, anchor="center")

        # Bind the mouse wheel to scroll the canvas
        self.root.bind_all("<MouseWheel>", self.on_mouse_wheel)

        # Title label at the top (centered)
        self.title_label = tk.Label(self.main_frame, text="Chem Formula Pro", font=("algerian", 40), fg="darkblue", bg="#f0f8ff")
        self.title_label.grid(row=0, column=0, pady=10, sticky="n")

        # Create a frame for the periodic table
        self.periodic_table_frame = tk.Frame(self.main_frame, bg="#f0f8ff")
        self.periodic_table_frame.grid(row=1, column=0, pady=20, sticky="nsew")

        # Create the periodic table buttons with colors
        self.create_periodic_table()

        # Create a frame for the output section (reaction and info)
        self.output_frame = tk.Frame(self.main_frame, bg="#f0f8ff", bd=2, relief=tk.SUNKEN)
        self.output_frame.grid(row=2, column=0, pady=20, padx=10, sticky="nsew")

        # Reaction Output Section
        self.output_label = tk.Label(self.output_frame, text="Reaction Output:", font=("Helvetica", 16), fg="green", bg="#f0f8ff")
        self.output_label.grid(row=0, column=0, padx=10, pady=5, sticky='w')

        self.output_box = tk.Text(self.output_frame, height=6, width=50, font=("Helvetica", 14), state='disabled', bg="#ffffff", wrap="word")
        self.output_box.grid(row=1, column=0, padx=10, pady=5)

        # Info box to show reaction information
        self.info_frame = tk.Frame(self.output_frame, bg="#f0f8ff", bd=2, relief=tk.SUNKEN)
        self.info_frame.grid(row=2, column=0, padx=10, pady=10, sticky='ew')

        self.info_label = tk.Label(self.info_frame, text="Reaction Information:", font=("Helvetica", 16), fg="green", bg="#f0f8ff")
        self.info_label.pack(pady=5)

        self.info_box = tk.Text(self.info_frame, height=6, width=50, font=("Helvetica", 14), state='disabled', bg="#ffffff", wrap="word")
        self.info_box.pack(padx=10, pady=5)

        # Create a frame for the buttons below the output box
        button_frame = tk.Frame(self.output_frame, bg="#f0f8ff")
        button_frame.grid(row=4, column=0, pady=10, sticky='nsew')

        # Reset Button
        self.reset_button = tk.Button(button_frame, text="Reset", command=self.reset_selection, font=("Helvetica", 12), bg="orange", width=10)
        self.reset_button.pack(side="left", padx=20)

        # Info Button
        self.info_button = tk.Button(button_frame, text="Info", command=self.display_info, state='disabled', font=("Helvetica", 12), bg="lightblue", width=10)
        self.info_button.pack(side="left", padx=20)

        # Exit Button
        self.exit_button = tk.Button(button_frame, text="Exit", command=self.root.quit, font=("Helvetica", 12), bg="red", fg="white", width=10)
        self.exit_button.pack(side="left", padx=20)

        # Configure grid to expand properly
        self.main_frame.grid_rowconfigure(0, weight=0)  # Title row
        self.main_frame.grid_rowconfigure(1, weight=1)  # Periodic table row
        self.main_frame.grid_rowconfigure(2, weight=1)  # Output row
        self.main_frame.grid_columnconfigure(0, weight=1)  # Center column

        self.first_element = None
        self.second_element = None

    def on_mouse_wheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def create_periodic_table(self):
        for symbol, name, color, row, col, elem_type in ELEMENTS:
            button = tk.Button(self.periodic_table_frame, text=symbol, bg=color, width=4, height=2, font=("Helvetica", 10),
                               command=lambda s=symbol, n=name: self.element_selected(s, n))
            button.grid(row=row, column=col, padx=5, pady=5)

        # Add an outline around the periodic table
        self.periodic_table_frame.configure(bd=2, relief=tk.RAISED)

    def element_selected(self, symbol, name):
        if self.first_element is None:
            self.first_element = (symbol, name)
            self.update_output(f"First element: {self.first_element[0]} ({self.first_element[1]})\n")
        elif self.second_element is None:
            self.second_element = (symbol, name)
            self.update_output(f"Second element: {self.second_element[0]} ({self.second_element[1]})\n")
            self.display_reaction()
            self.info_button.config(state='normal')
        else:
            messagebox.showinfo("Selection Error", "You can only select two elements. Please reset.")

    def display_reaction(self):
        if self.first_element and self.second_element:
            reaction = REACTIONS.get((self.first_element[0], self.second_element[0])) or \
                       REACTIONS.get((self.second_element[0], self.first_element[0]))
            if reaction:
                message = (f"First element: {self.first_element[0]} ({self.first_element[1]})\n"
                           f"Second element: {self.second_element[0]} ({self.second_element[1]})\n"
                           f"Result: {self.first_element[0]} + {self.second_element[0]} --> {reaction}\n")
            else:
                message = (f"First element: {self.first_element[0]} ({self.first_element[1]})\n"
                           f"Second element: {self.second_element[0]} ({self.second_element[1]})\n"
                           f"Result: {self.first_element[0]} + {self.second_element[0]} --> No reaction found\n")

            self.update_output(message)

    def display_info(self):
        if self.first_element and self.second_element:
            reaction = (self.first_element[0], self.second_element[0])
            reaction_key = f"{reaction[0]} + {reaction[1]}"
            reverse_reaction_key = f"{reaction[1]} + {reaction[0]}"
            info = INFORMATION.get(reaction_key) or INFORMATION.get(reverse_reaction_key)

            if info:
                info_message = (f"Temperature: {info['temperature']}\n"
                                f"Uses:\n" +
                                "\n".join(info['uses']) + "\n")
                self.info_box.configure(state='normal')
                self.info_box.delete(1.0, tk.END)
                self.info_box.insert(tk.END, info_message)
                self.info_box.configure(state='disabled')
            else:
                messagebox.showinfo("Info", "No information found for this reaction.")

    def update_output(self, message):
        self.output_box.configure(state='normal')
        self.output_box.delete(1.0, tk.END)
        self.output_box.insert(tk.END, message)
        self.output_box.configure(state='disabled')

    def reset_selection(self):
        self.first_element = None
        self.second_element = None
        self.output_box.configure(state='normal')
        self.output_box.delete(1.0, tk.END)
        self.output_box.configure(state='disabled')
        self.info_box.configure(state='normal')
        self.info_box.delete(1.0, tk.END)
        self.info_box.configure(state='disabled')
        self.info_button.config(state='disabled')

if __name__ == "__main__":
    root = tk.Tk()
    app = PeriodicTableApp(root)
    root.mainloop()



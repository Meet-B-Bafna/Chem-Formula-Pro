import tkinter as tk
from tkinter import messagebox
 
# Element data for the complete periodic table with layout information and types
ELEMENTS = [
    # (Symbol, Name, Color, Row, Column, Type)
    ('H', 'Hydrogen', 'lightgreen', 1, 1, 'non-metal'), ('He', 'Helium', 'lightyellow', 1, 18, 'noble gas'),
    ('Li', 'Lithium', 'lightblue', 2, 1, 'metal'), ('Be', 'Beryllium', 'lightblue', 2, 2, 'metal'),
    ('B', 'Boron', 'lightpink', 2, 13, 'metalloid'), ('C', 'Carbon', 'lightgreen', 2, 14, 'non-metal'),
    ('N', 'Nitrogen', 'lightgreen', 2, 15, 'non-metal'), ('O', 'Oxygen', 'lightgreen', 2, 16, 'non-metal'),
    ('F', 'Fluorine', 'lightgreen', 2, 17, 'non-metal'), ('Ne', 'Neon', 'lightyellow', 2, 18, 'noble gas'),
    ('Na', 'Sodium', 'lightblue', 3, 1, 'metal'), ('Mg', 'Magnesium', 'lightblue', 3, 2, 'metal'),
    ('Al', 'Aluminum', 'lightblue', 3, 13, 'metal'), ('Si', 'Silicon', 'lightpink', 3, 14, 'metalloid'),
    ('P', 'Phosphorus', 'lightgreen', 3, 15, 'non-metal'), ('S', 'Sulfur', 'lightgreen', 3, 16, 'non-metal'),
    ('Cl', 'Chlorine', 'lightgreen', 3, 17, 'non-metal'), ('Ar', 'Argon', 'lightyellow', 3, 18, 'noble gas'),
    ('K', 'Potassium', 'lightblue', 4, 1, 'metal'), ('Ca', 'Calcium', 'lightblue', 4, 2, 'metal'),
    ('Sc', 'Scandium', 'lightblue', 4, 3, 'metal'), ('Ti', 'Titanium', 'lightblue', 4, 4, 'metal'),
    ('V', 'Vanadium', 'lightblue', 4, 5, 'metal'), ('Cr', 'Chromium', 'lightblue', 4, 6, 'metal'),
    ('Mn', 'Manganese', 'lightblue', 4, 7, 'metal'), ('Fe', 'Iron', 'lightblue', 4, 8, 'metal'),
    ('Co', 'Cobalt', 'lightblue', 4, 9, 'metal'), ('Ni', 'Nickel', 'lightblue', 4, 10, 'metal'),
    ('Cu', 'Copper', 'lightblue', 4, 11, 'metal'), ('Zn', 'Zinc', 'lightblue', 4, 12, 'metal'),
    ('Ga', 'Gallium', 'lightblue', 4, 13, 'metal'), ('Ge', 'Germanium', 'lightpink', 4, 14, 'metalloid'),
    ('As', 'Arsenic', 'lightpink', 4, 15, 'metalloid'), ('Se', 'Selenium', 'lightgreen', 4, 16, 'non-metal'),
    ('Br', 'Bromine', 'lightgreen', 4, 17, 'non-metal'), ('Kr', 'Krypton', 'lightyellow', 4, 18, 'noble gas'),
    ('Rb', 'Rubidium', 'lightblue', 5, 1, 'metal'), ('Sr', 'Strontium', 'lightblue', 5, 2, 'metal'),
    ('Y', 'Yttrium', 'lightblue', 5, 3, 'metal'), ('Zr', 'Zirconium', 'lightblue', 5, 4, 'metal'),
    ('Nb', 'Niobium', 'lightblue', 5, 5, 'metal'), ('Mo', 'Molybdenum', 'lightblue', 5, 6, 'metal'),
    ('Tc', 'Technetium', 'lightblue', 5, 7, 'metal'), ('Ru', 'Ruthenium', 'lightblue', 5, 8, 'metal'),
    ('Rh', 'Rhodium', 'lightblue', 5, 9, 'metal'), ('Pd', 'Palladium', 'lightblue', 5, 10, 'metal'),
    ('Ag', 'Silver', 'lightblue', 5, 11, 'metal'), ('Cd', 'Cadmium', 'lightblue', 5, 12, 'metal'),
    ('In', 'Indium', 'lightblue', 5, 13, 'metal'), ('Sn', 'Tin', 'lightblue', 5, 14, 'metal'),
    ('Sb', 'Antimony', 'lightpink', 5, 15, 'metalloid'), ('Te', 'Tellurium', 'lightpink', 5, 16, 'metalloid'),
    ('I', 'Iodine', 'lightgreen', 5, 17, 'non-metal'), ('Xe', 'Xenon', 'lightyellow', 5, 18, 'noble gas'),
    ('Cs', 'Cesium', 'lightblue', 6, 1, 'metal'), ('Ba', 'Barium', 'lightblue', 6, 2, 'metal'),
    ('La', 'Lanthanum', 'lightblue', 6, 3, 'metal'), ('Hf', 'Hafnium', 'lightblue', 6, 4, 'metal'),
    ('Ta', 'Tantalum', 'lightblue', 6, 5, 'metal'), ('W', 'Tungsten', 'lightblue', 6, 6, 'metal'),
    ('Re', 'Rhenium', 'lightblue', 6, 7, 'metal'), ('Os', 'Osmium', 'lightblue', 6, 8, 'metal'),
    ('Ir', 'Iridium', 'lightblue', 6, 9, 'metal'), ('Pt', 'Platinum', 'lightblue', 6, 10, 'metal'),
    ('Au', 'Gold', 'lightblue', 6, 11, 'metal'), ('Hg', 'Mercury', 'lightblue', 6, 12, 'metal'),
    ('Tl', 'Thallium', 'lightblue', 6, 13, 'metal'), ('Pb', 'Lead', 'lightblue', 6, 14, 'metal'),
    ('Bi', 'Bismuth', 'lightpink', 6, 15, 'metalloid'), ('Po', 'Polonium', 'lightpink', 6, 16, 'metalloid'),
    ('At', 'Astatine', 'lightgreen', 6, 17, 'non-metal'), ('Rn', 'Radon', 'lightyellow', 6, 18, 'noble gas'),
    ('Fr', 'Francium', 'lightblue', 7, 1, 'metal'), ('Ra', 'Radium', 'lightblue', 7, 2, 'metal'),
]

# Reaction dictionary

import sys
sys.path.append(r"C:\Users\MEETB\OneDrive\Desktop\meet miniproject\reactions.py")
from reactions import REACTIONS

class PeriodicTableApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x700")
        self.root.title("Periodic Table Reaction Finder")
        
         # Title label at the top
        self.title_label = tk.Label(self.root, text="Chem Formula Pro", font=("algerian", 30))
        self.title_label.pack(pady=10)

        self.first_element = None
        self.second_element = None

        # Output box to show the result
        self.output_label = tk.Label(self.root, text="Reaction Output:", font=("Helvetica", 14))
        self.output_label.pack(pady=10)
        
        self.output_box = tk.Text(self.root, height=6, width=50, font=("Helvetica", 14), state='disabled')
        self.output_box.pack()

        # Periodic Table Buttons
        self.create_periodic_table()

       
    def create_periodic_table(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=20)

        for symbol, name, color, row, col, elem_type in ELEMENTS:
            button = tk.Button(frame, text=symbol, bg=color, width=4, height=2, font=("Helvetica", 10),
                               command=lambda s=symbol, n=name: self.element_selected(s, n))
            button.grid(row=row, column=col, padx=5, pady=5)

    def element_selected(self, symbol, name):
        if self.first_element is None:
            self.first_element = (symbol, name)  # Store as tuple (symbol, name)
            self.update_output(f"First element: {self.first_element[0]} ({self.first_element[1]})\n")
        elif self.second_element is None:
            self.second_element = (symbol, name)  # Store as tuple (symbol, name)
            self.update_output(f"Second element: {self.second_element[0]} ({self.second_element[1]})\n")
            self.display_reaction()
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

            # Reset selections
            self.first_element = None
            self.second_element = None

    def update_output(self, message):
        self.output_box.config(state='normal')
        self.output_box.delete(1.0, tk.END)
        self.output_box.insert(tk.END, message)
        self.output_box.config(state='disabled')

if __name__ == "__main__":
    root = tk.Tk()
    app = PeriodicTableApp(root)
    root.mainloop()

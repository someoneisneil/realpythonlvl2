import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)

        self.expression = ""

        # Display screen
        self.display_var = tk.StringVar()
        display = tk.Entry(
            root, 
            textvariable=self.display_var, 
            font=("Arial", 24), 
            bd=10, 
            insertwidth=2, 
            width=14, 
            borderwidth=4, 
            justify="right"
        )
        display.grid(row=0, column=0, columnspan=4, padx=10, pady=15)

        # Button layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
        ]

        # Create and place buttons on the grid
        for (text, row, col) in buttons:
            if text == '=':
                btn = tk.Button(root, text=text, font=("Arial", 18), height=2, width=4,
                                command=self.calculate)
            elif text == 'C':
                btn = tk.Button(root, text=text, font=("Arial", 18), height=2, width=4,
                                command=self.clear)
            else:
                btn = tk.Button(root, text=text, font=("Arial", 18), height=2, width=4,
                                command=lambda t=text: self.press(t))
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # Make grid cells expand evenly
        for i in range(5):
            root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)

    def press(self, key):
        self.expression += str(key)
        self.display_var.set(self.expression)

    def clear(self):
        self.expression = ""
        self.display_var.set("")

    def calculate(self):
        try:
            # Evaluate the math expression safely
            result = str(eval(self.expression))
            self.display_var.set(result)
            self.expression = result
        except ZeroDivisionError:
            self.display_var.set("Cannot divide by 0")
            self.expression = ""
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

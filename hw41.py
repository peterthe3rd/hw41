import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Multiply Two Numbers")

    tk.Label(root, text="Number 1").pack(padx=10, pady=(10,0))
    a_entry = tk.Entry(root); a_entry.pack(padx=10, pady=5)

    tk.Label(root, text="Number 2").pack(padx=10, pady=(5,0))
    b_entry = tk.Entry(root); b_entry.pack(padx=10, pady=5)

    result = tk.Label(root, text="Product: ")
    result.pack(padx=10, pady=10)

    def calc(event=None):
        try:
            a = float(a_entry.get())
            b = float(b_entry.get())
            result.config(text=f"Product: {a * b}")
        except ValueError:
            result.config(text="Please enter valid numbers")

    tk.Button(root, text="Calculate", command=calc).pack(pady=(0,10))
    root.bind("<Return>", calc)
    a_entry.focus()
    root.mainloop()

if __name__ == "__main__":
    main()
from pathlib import Path
import tkinter as tk
from tkinter import messagebox


# Determine the ticket price based on the number of tickets.
def ticket_price(quantity):
    if quantity >= 25:
        return 50.0
    elif quantity >= 10:
        return 60.0
    elif quantity >= 5:
        return 70.0
    return 75.0


# Calculate and format the ticket order for display.
def calculate_order(quantity):
    price = ticket_price(quantity)
    total = quantity * price
    return (f"{'Tickets':<12}{'Price/Ticket':>15}{'Total Cost':>15}\n"
            f"{quantity:<12}{price:>15,.2f}{total:>15,.2f}")


# Save each order, creating the file if necessary or appending if it exists.
def save_results(result, filename=Path(__file__).with_name('M16_results.txt')):
    with open(filename, 'a', encoding='utf-8') as results_file:
        results_file.write(result + '\n\n')


# Read the window input, validate it and display the results.
def calculate():
    try:
        quantity = int(quantity_entry.get())
        if quantity <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror('Invalid input', 'Enter a positive whole number.')
        return
    result = calculate_order(quantity)
    try:
        save_results(result)
    except OSError as error:
        messagebox.showerror("File error", str(error))
        return
    result_label.config(text=result)
    print(result)


# Create the input window and start the GUI event loop.
def main():
    global quantity_entry, result_label
    window = tk.Tk()
    window.title('Concert Ticket Calculator')
    tk.Label(window, text='Number of concert tickets:').pack(padx=20, pady=10)
    quantity_entry = tk.Entry(window)
    quantity_entry.pack(pady=5)
    tk.Button(window, text='Calculate', command=calculate).pack(pady=10)
    result_label = tk.Label(window, text='', font=('Courier', 13), justify='left')
    result_label.pack(padx=20, pady=10)
    tk.Button(window, text='Exit', command=window.destroy).pack(pady=10)
    quantity_entry.focus_set()
    window.mainloop()


if __name__ == '__main__':
    main()

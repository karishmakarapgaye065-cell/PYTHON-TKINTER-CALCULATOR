
import tkinter as tk


# Create the main window
root = tk.Tk()

root.title("Python Calculator")
root.geometry("350x400")
root.resizable(False, False)


# Variable to store the display value
display_value = tk.StringVar()


# Function to display the clicked button value
def button_click(value):

    current_value = display_value.get()

    display_value.set(current_value + str(value))


# Function to clear the display
def clear_display():

    display_value.set("")


# Function to calculate the result
def calculate():

    expression = display_value.get()

    try:

        result = eval(expression)

        display_value.set(str(result))

    except ZeroDivisionError:

        display_value.set("Cannot divide by zero")

    except Exception:

        display_value.set("Invalid Expression")


# Create the display
display = tk.Entry(
    root,
    textvariable=display_value,
    font=("Arial", 24),
    justify="right",
    bd=5
)

display.pack(
    fill="x",
    padx=10,
    pady=20
)


# Create a frame to hold the buttons
button_frame = tk.Frame(root)

button_frame.pack()


# List of calculator buttons
buttons = [
    ["7", "8", "9", "+"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "*"],
    ["C", "0", "=", "/"]
]


# Create buttons using loops
for row in range(4):

    for column in range(4):

        button_text = buttons[row][column]

        # Create a button
        button = tk.Button(
            button_frame,
            text=button_text,
            font=("Arial", 18),
            width=5,
            height=2
        )

        # Handle button click
        if button_text == "C":

            button.config(
                command=clear_display
            )

        elif button_text == "=":

            button.config(
                command=calculate
            )

        else:

            button.config(
                command=lambda value=button_text:
                button_click(value)
            )

        # Position the button
        button.grid(
            row=row,
            column=column,
            padx=2,
            pady=2
        )


# Run the application
root.mainloop()

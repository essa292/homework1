from tkinter import *

# Create main window
root = Tk()
root.title("Here's the product")
root.geometry("400x400")

# Label
label = Label(root, text="Here's the product")
label.pack()

# Buttons
start_button = Button(root, text="Start your project")
start_button.pack()

submit_button = Button(root, text="Submit your project")
submit_button.pack()

# Text widget
text_widget = Text(root, height=10, width=40)
text_widget.pack()

# Canvas
canvas = Canvas(root, width=100, height=100)
canvas.pack()

# Entry widget
entry = Entry(root)
entry.pack()

# Checkbutton
check_var = IntVar()
check_button = Checkbutton(root, text="Coding is fun", variable=check_var)
check_button.pack()

# Radiobuttons
radio_var = StringVar()
radio_yes = Radiobutton(root, text="Yes", variable=radio_var, value="Yes")
radio_yes.pack()

radio_no = Radiobutton(root, text="No", variable=radio_var, value="No")
radio_no.pack()

# Run the app
root.mainloop()

# import necessary libraries
from tkinter import *
from datetime import date

# Create window
root =Tk()
root.title('Gettind satrted with widgets')
root.geometry('400x300')

# Add widgtes and label
lbl = Label(text = 'Hey there!', fg = 'white', bg = '#072F5F', height = 1, width = 300)

# Add label for getting name as input from user
# use entry widget to create a text box for user to enter details
name_lbl = Label(text = 'Full Name', bg = '#389503')
name_entry = Entry()

# Function to display message
def display():
    # Read input given by user
    name = name_entry.get()
    # Declaring a global variable to make it accessible any where in the program
    global message 
    message = "Welcome to the Application! \nToday's date is: "
    greet = "Hello" + name + "\n"

    # Dsiplay details in a text box
    # Specify where to add the details inside the text box
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

# Add a text widget to display info et messages
text_box = Text(height = 3)

# Add button and give value of command as name of function
# Press function, display function will be called automatcally
btn = Button(text = 'Begin', command = display, height = 1, bg = '#1251A0',fg = 'white' )

# Organise all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()
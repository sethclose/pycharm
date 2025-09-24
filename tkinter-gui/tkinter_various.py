import tkinter

window = tkinter.Tk()

# TITLE
window.title("TITLE")
window.minsize(300,300)

# LABEL
my_label = tkinter.Label(window, text="LABEL", font=("Arial", 12, "bold"))
my_label.pack(side="bottom")
my_label["text"] = "New Label"
my_label.config(text="Newer Label")

# BUTTON
def button_clicked():
    my_label["text"] = f"Entered:  {input.get()}"
    print("Clicked!")
my_button = tkinter.Button(window, text="BUTTON", command=button_clicked)
my_button.pack(side="right")

# ENTRY
input = tkinter.Entry()
input.insert(tkinter.END, string="Enter Something")
input.pack(side="left")

# TEXT BOX
text = tkinter.Text(window, height=5,width=50)
text.focus() #Cursor
text.insert(tkinter.END, "Example of multi-line text, et cetera.")
print(text.get("1.3", tkinter.END)) # Value at line 1, character 3
text.pack()

# SPINBOX - Increment
# SCALE - Slider
# CHECKBUTTON - Checkbox
# RADIOBUTTON
# LISTBOX





window.mainloop()
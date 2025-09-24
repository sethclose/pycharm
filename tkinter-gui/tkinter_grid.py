import tkinter

window = tkinter.Tk()

# TITLE
window.title("TITLE")
window.minsize(500,300)
window["padx"] = 90
window["pady"] = 90

# LABEL
my_label = tkinter.Label(window, text="LABEL", font=("Arial", 12, "bold"))
#my_label.place(x=25, y=25)
my_label.grid(column=0, row=0)
my_label["text"] = "New Label"
my_label.config(text="Newer Label")

# BUTTON
def button_clicked():
    my_label["text"] = f"Entered:  {input.get()}"
    print("Clicked!")
button_1 = tkinter.Button(window, text="BUTTON", command=button_clicked)
button_1.grid(column=1, row=1)
button_2 = tkinter.Button(window, text="BUTTON2", command=button_clicked)
button_2.grid(column=3, row=3)
button_3 = tkinter.Button(window, text="BUTTON3", command=button_clicked)
button_3.grid(column=2, row=2)




window.mainloop()
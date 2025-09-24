import tkinter

KM_TO_MILES = 1.60934
miles = 0
kilometers = 0

window = tkinter.Tk()
window.title("Miles to Kilometers")
window.minsize(500,300)
window["padx"] = 50
window["pady"] = 50

my_label_1 = tkinter.Label(window, text="Enter Miles:", font=("Arial", 12, "bold"))
my_label_1.grid(column=0, row=0)
my_label_2 = tkinter.Label(window, text="Kilometers:", font=("Arial", 12, "bold"))
my_label_2.grid(column=0, row=1)
my_label_3 = tkinter.Label(window, text="0", font=("Arial", 12, "bold"))
my_label_3.grid(column=1, row=1)

text_input = tkinter.Entry()
text_input.insert(tkinter.END, string="Number, Please")
text_input.grid(column=1, row=0)


def button_clicked():
    print("Clicked!")
    num_miles = text_input.get()
    num_kilometers = float(num_miles) * KM_TO_MILES
    my_label_3["text"] = f"{num_kilometers:.1f}"

button_1 = tkinter.Button(window, text="Enter", command=button_clicked)
button_1.grid(column=2, row=0)





window.mainloop()
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
window = Tk()
window.title("Text Editor")
window.geometry("400x400")
f1 = Frame(window, height=400, width=90, bg="lightblue")
f1.pack(side=LEFT)
def open_file():
    file = askopenfilename(defaultextension=".txt", filetypes=[("All Files", "*.*"), ("Text Documents", "*.txt")])
    if file:
        text_area.delete(1.0, END)
        with open(file, "r") as f:
            text_area.insert(END, f.read())
def save_file():
    file = asksaveasfilename(defaultextension=".txt", filetypes=[("All Files", "*.*"), ("Text Documents", "*.txt")])
    if file:
        with open(file, "w") as f:
            f.write(text_area.get(1.0, END))
button1 = Button(f1, text="Open", width=10, height=2, command=open_file)
button1.place(x=5, y=25)
button2 = Button(f1, text="Save as", width=10, height=2, command=save_file)
button2.place(x=5, y=75)
text_area = Text(window, height=400, width=310)
text_area.pack(side=RIGHT)

window.mainloop()
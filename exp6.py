from tkinter import *
root=Tk()
root.title("My First GUI")
root.geometry("300x200")
label=Label(root,text="welcome to python")
label.pack()
button=Button(root,text="click Me")
button.pack()
root.mainloop()

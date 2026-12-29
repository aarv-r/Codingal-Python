from tkinter import *
from datetime import date

window=Tk()

window.title("Hello world")
window.geometry=("600/400")

label=Label(window,text="Hi There!",bg="yellow",fg="black",width=600)
another_label=Label(window,text="what is your name?",bg="pink",fg="black",width=600)
user=Entry(window)

def display():
    input=user.get()
    global msg
    msg="Hello there "+input+"\n"
    msg2="Today's date is "+str(date.today())+"\n"
    msg3="This is an example of widgets"+"\n"
    box.delete(1.0,END)
    box.insert(END,msg)
    box.insert(END,msg2)
    box.insert(END,msg3)
box=Text(window,width=500)
button=Button(window,text="Continue", bg="#80532D",fg="white",command=display)
label.pack()
another_label.pack()
user.pack()
button.pack()
box.pack()
window.mainloop()

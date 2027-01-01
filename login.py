from tkinter import *
root = Tk()
root.title('loginapp')
root.geometry('400x400')

frame=Frame(master=root, height=200, width=360, bg='grey')
lbl1=Label(frame, text = 'full name', bg="white", fg="grey")
lbl2=Label(frame, text = 'email', bg='white', fg='grey')
lbl3=Label(frame, text = 'password', bg='white', fg='grey')

name_entry=Entry(frame)
email_entry=Entry(frame)
password_entry=Entry(frame, show='*')

def display():
    name=name_entry.get()
    greet = "Hey" +name
    message = "\ncongrats!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox=Text(frame, height=5, width=30)

btn = Button(text = "createaccount", command=display, bg="red")
frame.place(x=20,y=0)
lbl1.place(x=20,y=0)
lbl2.place(x=20,y=40)
lbl3.place(x=20,y=80)
name_entry.place(x=20,y=20)
email_entry.place(x=20,y=60)
password_entry.place(x=20,y=100)
btn.place(x=20,y=140)
textbox.place(y=250)

root.mainloop()
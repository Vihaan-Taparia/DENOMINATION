from tkinter import *

root=Tk()
root.geometry("600x500")
root.title("main")

def topwin():
    top=Toplevel()
    top.geometry("350x300")
    top.title("toplevel")

    l2=Label(top,text="This is a toplevel window")

    
    top.mainloop()

l = Label(root,text="This is a root window")
btn = Button(root,text="Click here to open another window",command=topwin)

l.pack()
btn.pack()
root.mainloop()
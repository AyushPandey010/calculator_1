# first project so called calculator by python programming language
#first of all import all libraries
import tkinter as tk
import math
#create a window by tk.Tk() which creates a new window
root=tk.Tk()
#give it a main title
root.title("SCIENTIFIC CALCULATOR")
#sett the window size (using it 400x550)
root.geometry("400x600")
#choose appropriate colour(using black)
root.configure(bg="black")
#create a heading ,, tk.label(...)-creates the text,root-places inside our window,text-set the display words,font-changes the font style and size,fg-text colour
#pack()-places the heading in the window,pady=20-adds vertical space
heading=tk.Label(
    root,
    text="SCIENTIFIC CALCULATOR",
    font=("arial",16,"bold"),
    bg="black",
    fg="white"
)

heading.pack(pady=20)
#creating the display,,entry()-creats an input box, justify="right"-aligns text to the right,padx=20-adds horizontal spacing,fill="x"makes the box stretch
#horizontally
display=tk.Entry(
    root,
    font=("Arial",22),
    bg="#222222",
    fg="white",
    justify="right"
)

display.pack(padx=20,pady=20,fill="x")
#create an area for calculator buttons,,frame()-creates a container inside our window ,root-means the container belongs to our main window,bg-background colour
#pack()places the container in the window 
button_frame=tk.Frame(root,bg="black")
button_frame.pack(pady=10)
#create a button to function,,if value =="=":-checks whether equals was clicked,display.get()-reads what's written in display,eval(expression)-calculate
#calculates the mathematical expression , display.delete()-clears the display,display.insert()-shows the answer,else:,if its not equals,insert the button value
def button_click(value):
    if value=="C":
        display.delete(0,tk.END)
    elif value=="DEL":
        current=display.get()
        display.delete(0,tk.END)
        display.insert(0,current[:-1])
    elif value=="CE":
        current=display.get()
        operators="+*/"
        last_operator=max(
            current.rfind(op)for op in operators
        )
        minus_position=current.rfind("-")
        last_operator=max(last_operator,
minus_position)
        display.delete(0,tk.END)
        display.insert(0,current[:last_operator+1])
    elif value=="=":
        try:
            expression=display.get()
            result=eval(expression)
            display.delete(0,tk.END)
            display.insert(tk.END,result)
        except Exception as e:
            display.delete(0,tk.END)
            display.insert(tk.END,"Error")
    else:
        display.insert(tk.END,value)
#create alive buttons,,buttons =stores all button labels , for -repeats instructions ,tk.button()-creates a button,text=-text shown at the button,command=-
#what happens when clicked,grid()-arranges buttons in rows and columns,row-vertical position,column-horizontal position.
buttons=[
    "C","CE","DEL","/",
    "7","8","9","*",
    "4","5","6","-",
    "1","2","3","+",
    "0",".","=","%"
]
row=0
column=0
for button in buttons:
    tk.Button(
        button_frame,
        text=button,
        font=("Arial",18),
        width=5,
        height=2,
        bg="#333333",
        fg="white",
        command=lambda x=button:button_click(x)
    ).grid(row=row,column=column,padx=5,
pady=5)
    column=column+1
    if column>3:
        column=0
        row=row+1

    
#keeping the window open
root.mainloop()

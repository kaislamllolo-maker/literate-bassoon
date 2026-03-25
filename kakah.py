from tkinter import *
from datetime import date 
root = Tk()
root.title("Getting Started with widgets")
root.geometry("400x300")
ibl  = Label( text = "Hey There!",fg  = 'black',bg = "#000000", height=9,width = 900)
name_ibl =Label(text ="FULL NAME IS NEEDED",bg = '#000000')
nameentery = Entry()
def display():
    name= nameentery.get()
    global Message
    name = nameentery.get()
    Message = "WELCOME TO THE APPLICATIN  \nTHE TIME IS:"
    greeting = "Hello" +name+"\n"
    text_box.insert(END,greeting)
    text_box.insert(END,Message)
    text_box.insert(END,date.today())
text_box = Text(height = 3)
tabtabitabtabtabtabadiwassabisabsbsabsabsi = Button(text='Begin',command=display,height = 1, bg = '#000000',fg='black')
ibl.pack()
name_ibl.pack()
nameentery.pack()
tabtabitabtabtabtabadiwassabisabsbsabsabsi.pack()
text_box.pack()
root.mainloop()
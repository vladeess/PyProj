from tkinter import *
tk=Tk()
tk.geometry('400x400')
tk.resizable(0,0)



mainmenu = Menu(tk)
tk.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label='Play')
filemenu.add_command(label='Save Game')

mainmenu.add_cascade(label='File',menu=filemenu)
mainmenu.add_cascade(label='Setting')

tk.mainloop()
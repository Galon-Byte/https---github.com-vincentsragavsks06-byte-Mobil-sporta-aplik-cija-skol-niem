from tkinter import *

window = Tk() # instantiate an instance of a window
window.geometry("420x420") # Affects the size of the window, when it appears
window.title("Register UI")

# icon = PhotoImage(file='(filename)')
# window.iconphoto(True, icon) # Affects the Icon on window

window.config(background="white") # You can enter a name or hexcode for a colour

# Labels


labelregisterusername = Label(window, text="Register Username")
labelregisterpassword = Label(window, text="Register Password")
labelloginpassword = Label(window, text="Login Password")
labelloginusername = Label(window, text="Login Username")
Registry = {}


#Input
def register():
    usernameregister = str(registerusernameentry.get())
    passwordregister = str(registerpassentry.get())
    
    if usernameregister in Registry:
        print("This username already exists")
    else:
        Registry[usernameregister] = passwordregister

def login():
    usernamelogin = loginusernameentry.get()
    passwordlogin = loginpassentry.get()
    if Registry[usernamelogin] == passwordlogin:
        print("Access granted")
    else: print("Access denied")



registerbutton = Button(window, text="Register", command=register)
registerusernameentry = Entry(window)
registerpassentry = Entry(window)

loginbutton = Button(window, text="Login", command=login)
loginusernameentry = Entry(window)
loginpassentry = Entry(window)




labelregisterusername.pack()

registerusernameentry.pack()

labelregisterpassword.pack()

registerpassentry.pack()

registerbutton.pack()

#

labelloginusername.pack()

loginusernameentry.pack()

labelloginpassword.pack()

loginpassentry.pack()

loginbutton.pack()


window.mainloop() #place window on a computer screen. Listens to events

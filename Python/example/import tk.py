from tkinter import * # built in library to create GUI for applications.
from PIL import ImageTk, Image  # For handling images in Tkinter

#create a main window
root = Tk()

root.title('Weather program')
root.geometry('500x500')   #spcific size of window
 
 # for image 
img = Image.open(r'C:\Users\Admin\Downloads\wallpaperflare.com_wallpaper.jpg')
resize_img=img.resize((600,400))
img=ImageTk.PhotoImage(resize_img)
img_label=Label(root,image=img)
img_label.pack(pady=(50,50))  # padding 

# for text
text_label=Label(root,text="world" , fg='blue' , font=(('verdana'),25) )
text_label.pack()
#text_label.config(font=('verdana',24))


#run the applicaiton's main loop
root.mainloop()     

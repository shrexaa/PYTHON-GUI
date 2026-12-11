import tkinter as tk
root = tk.Tk()
root.title("Registration Form")
root.geometry("500x450")
root.resizable(False,False)

heading = tk.Label(root,text="Registration Form",font=("Times New Roman",20,"bold"))
heading.pack(pady=15)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame,text="Name").grid(row=0,column=0, padx=18, pady=10 ,sticky="w")

name_entry = tk.Entry(frame,width=30)
name_entry.grid(row=0,column=1,pady=10)

tk.Label(frame,text="Email").grid(row=1,column=0,padx=18,sticky="w")
email_entry = tk.Entry(frame,width=30)
email_entry.grid(row=1,column=0,pady=10)

tk.Label(frame,text="Mobile Number").grid(row=2,column=0,padx=18,pady=10,sticky="w")
mobile_entry = tk.Entry(frame,width=30)
mobile_entry.grid(row=2,column=1,pady=10)

tk.Label(frame,text="Age").grid(row=3,column=0,padx=18,pady=10,sticky="w")
age_spinbox = tk.Spinbox(frame,from_=1,to=100,width=10)
age_spinbox.grid(row=3,column=1,pady=10)

tk.Label(frame,text="Gender").grid(row=4,column=0,padx=18,pady=10,sticky="w")
gender= tl

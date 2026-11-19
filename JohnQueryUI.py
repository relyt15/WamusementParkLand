import tkinter as tk
from gc import callbacks

root = tk.Tk()
root.title('WAMUSEMENT PARK LAND')
root.geometry("300x150")

text = tk.Text(root, height=8)
text.pack(padx=10, pady=10, expand=True,fill=tk.BOTH)

button = tk.Button(root, text="Execute")
button.pack(pady=20)

root.mainloop()
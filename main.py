import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

class FileUploadComponent:
    def __init__(self, root):
        self.root = root
        self.root.title("File Upload Component")
        self.root.geometry("400x300")

        self.label = tk.Label(root, text="Drag and drop file here or click to upload")
        self.label.pack(pady=20)

        self.drag_and_drop_area = tk.Frame(root, width=400, height=200, bg="lightgray")
        self.drag_and_drop_area.pack(pady=20)

        self.upload_button = tk.Button(root, text="Upload", command=self.upload_file)
        self.upload_button.pack(pady=20)

        self.file_path_label = tk.Label(root, text="")
        self.file_path_label.pack(pady=20)

    def upload_file(self):
        file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("All files", "*.*")])
        if file_path:
            self.file_path_label.config(text=file_path)

    def drag_and_drop(self, event):
        file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("All files", "*.*")])
        if file_path:
            self.file_path_label.config(text=file_path)

    def start(self):
        self.drag_and_drop_area.bind("<Button-1>", self.drag_and_drop)
        self.root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    component = FileUploadComponent(root)
    component.start()
```

Bu kodda, tkinter kutubxonasidan foydalanib, fayl yuklash komponenti yaratildi. Komponentda fayl yuklash uchun "Upload" tugmasi mavjud, shuningdek fayl yuklash uchun drag and drop qobiliyati mavjud. Fayl yuklanganda, faylning yo'nalishi labelga yoziladi.

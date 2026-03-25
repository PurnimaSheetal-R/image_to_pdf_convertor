import tkinter as tk
from tkinter import filedialog
import os
# You may need to install this: pip install img2pdf
import os

class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.image_paths = []
        self.output_pdf_name = tk.StringVar()
        
        # 1. INITIALIZE THE UI HERE
        self.initialize_ui()

    def initialize_ui(self):
        title_label = tk.Label(self.root, text="Image to PDF Convertor", font=("Helvetica", 16, "bold"))
        title_label.pack(pady=10)

        select_images_button = tk.Button(self.root, text="Select Images", command=self.select_images)
        select_images_button.pack(pady=(0, 10))

        self.selected_images_listbox = tk.Listbox(self.root, selectmode=tk.MULTIPLE)
        self.selected_images_listbox.pack(pady=(0, 10), fill=tk.BOTH, expand=True)

        label = tk.Label(self.root, text="Enter output PDF name:")
        label.pack()

        # 2. FIXED: textvariable (singular)
        pdf_name_entry = tk.Entry(self.root, textvariable=self.output_pdf_name, width=40, justify='center')
        pdf_name_entry.pack()
        
        convert_button = tk.Button(self.root, text="Convert to PDF", command=self.convert_images_to_pdf)
        convert_button.pack(pady=(0, 10))

    def select_images(self):
        # askopenfilenames returns a tuple of strings
        files = filedialog.askopenfilenames(title="Select Image", filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        if files:
            self.image_paths = list(files)
            self.updated_selected_images_listbox()

    # 3. FIXED: Added 'self' and logic to show names
    def updated_selected_images_listbox(self):
        self.selected_images_listbox.delete(0, tk.END)
        for path in self.image_paths:
            self.selected_images_listbox.insert(tk.END, os.path.basename(path))

    def convert_images_to_pdf(self):
        if not self.image_paths:
            return
        
        output_name = self.output_pdf_name.get() or "output"
        if not output_name.endswith('.pdf'):
            output_name += ".pdf"
            
        # Basic conversion logic using img2pdf
        try:
            with open(output_name, "wb") as f:
                f.write(img2pdf.convert(self.image_paths))
            print(f"Success: {output_name} created!")
        except Exception as e:
            print(f"Error: {e}")

def main():
    root = tk.Tk()
    root.title("Image to PDF")  
    root.geometry("400x450") # Give it enough height to show all elements
    converter = ImageToPDFConverter(root)
    root.mainloop()  

if __name__ == "__main__":
    main()
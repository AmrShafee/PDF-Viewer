from tkinter import *
from tkinter import filedialog
import fitz
from PIL import Image, ImageTk
import io

root = Tk()
root.geometry('500x650+700+200')
root.title('PDF Viewer')
root.configure(bg='white')

pdf_images = []
logo_image = None  # متغير لتخزين صورة اللوجو

def open_pdf():
    filename = filedialog.askopenfilename(
        filetypes=[('PDF Files', '*.pdf')]
    )
    
    if not filename:
        return
    
    # مسح الـ Canvas لإزالة صورة اللوجو
    canvas.delete("all")
    
    pdf_doc = fitz.open(filename)
    pdf_images.clear()
    y_pos = 10
    
    for page in pdf_doc:
        pix = page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2))
        img = Image.open(io.BytesIO(pix.tobytes("ppm")))
        
        img_width, img_height = img.size
        new_width = 450
        new_height = int((new_width / img_width) * img_height)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        photo_img = ImageTk.PhotoImage(img)
        pdf_images.append(photo_img)
        
        canvas.create_image(245, y_pos + new_height//2, image=photo_img, anchor="center")
        y_pos += new_height + 20
    
    canvas.config(scrollregion=canvas.bbox("all"))
    pdf_doc.close()

def on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas = Canvas(root, width=490, height=525, bg='white', bd=5, relief='groove')
canvas.place(x=5, y=50)
canvas.bind_all("<MouseWheel>", on_mousewheel)

# تحميل صورة اللوجو وعرضها
try:
    logo_pil = Image.open('logo.png')
    logo_pil = logo_pil.resize((450, 500), Image.Resampling.LANCZOS)
    logo_image = ImageTk.PhotoImage(logo_pil)
    canvas.create_image(245, 262, image=logo_image, anchor="center")
except:
    # إذا لم توجد الصورة، عرض رسالة بديلة
    canvas.create_text(245, 262, text="PDF Viewer\n\nClick 'OPEN PDF'\nto select a file", 
                       font=('Tajawal', 16), fill='gray', justify='center')

scrollbar = Scrollbar(root, orient=VERTICAL, command=canvas.yview)
scrollbar.place(x=480, y=50, height=525)
canvas.config(yscrollcommand=scrollbar.set)

Button(root, text='OPEN PDF', width=58, font='tajawal 14', 
       fg='white', bg='red', cursor='hand2', command=open_pdf).pack(pady=5)

Label(root, text='PDF VIEWER', font='Tajawal 14', fg='red', bg='white').place(x=200, y=600)

root.mainloop()
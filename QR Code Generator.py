import qrcode                    
import tkinter as tk             
from PIL import Image, ImageTk   

def generate_qr():
    try:
        text = entry.get() 
        if text == "":
            return  

        qr_image = qrcode.make(text)
        qr_image.save("Your_QRCODE.png")

        img = Image.open("Your_QRCODE.png")
        img = img.resize((200, 200)) 
        img_tk = ImageTk.PhotoImage(img)

        qr_label.config(image=img_tk)
        qr_label.image = img_tk  

    except Exception as e:
        print("Error QR:", e)

window = tk.Tk()
window.title("QR Code Generator => Pedram Ghaderi")
window.geometry("300x350")

entry = tk.Entry(window, width=30)
entry.pack(pady=10)  

generate_button = tk.Button(window, text="Generate", command=generate_qr)
generate_button.pack(pady=5)

qr_label = tk.Label(window)
qr_label.pack(pady=10)

window.mainloop()

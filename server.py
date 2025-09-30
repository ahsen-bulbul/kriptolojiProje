import tkinter as tk
from tkinter import ttk, messagebox
import socket
import json

def send_request():
    algo = combo_algo.get()
    key = entry_key.get()
    msg = text_msg.get("1.0", tk.END).strip()
    
    if not msg:
        messagebox.showwarning("Uyarı", "Şifreli mesaj boş olamaz!")
        return
    
    data = {"algo": algo, "mode": "decrypt", "msg": msg, "key": key}
    
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(("10.98.236.1", 12345))
        client.send(json.dumps(data).encode())
        response = client.recv(4096).decode()
        client.close()
        
        text_result.delete("1.0", tk.END)
        text_result.insert(tk.END, response)
    except Exception as e:
        messagebox.showerror("Hata", str(e))

# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("Sunucu - Mesaj Deşifreleme")

tk.Label(root, text="Deşifreleme Yöntemi:").pack()
combo_algo = ttk.Combobox(root, values=["Caesar", "Vigenere", "Route", "Rail Fence", "Playfair"])
combo_algo.current(0)
combo_algo.pack()

tk.Label(root, text="Anahtar:").pack()
entry_key = tk.Entry(root)
entry_key.insert(0, "3")
entry_key.pack()

tk.Label(root, text="Şifreli Mesaj:").pack()
text_msg = tk.Text(root, height=5, width=40)
text_msg.pack()

btn_decrypt = tk.Button(root, text="Deşifrele", command=send_request, bg="green", fg="white")
btn_decrypt.pack(pady=5)

tk.Label(root, text="Çözümlenmiş Mesaj:").pack()
text_result = tk.Text(root, height=5, width=40)
text_result.pack()

root.mainloop()

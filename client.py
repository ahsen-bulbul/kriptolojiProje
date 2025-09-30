import tkinter as tk
from tkinter import ttk, messagebox
import socket
import json

def send_request(mode):
    algo = combo_algo.get()
    key = entry_key.get()
    msg = text_msg.get("1.0", tk.END).strip()
    
    if not msg:
        messagebox.showwarning("Uyarı", "Mesaj boş olamaz!")
        return
    
    data = {"algo": algo, "mode": mode, "msg": msg, "key": key}
    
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
root.title("İstemci - Mesaj Şifreleme / Deşifreleme")

tk.Label(root, text="Algoritma Seç:").pack()
combo_algo = ttk.Combobox(root, values=["Caesar", "Vigenere", "Route", "Rail Fence", "Playfair"])
combo_algo.current(0)
combo_algo.pack()

tk.Label(root, text="Anahtar:").pack()
entry_key = tk.Entry(root)
entry_key.insert(0, "3")
entry_key.pack()

tk.Label(root, text="Mesaj:").pack()
text_msg = tk.Text(root, height=5, width=40)
text_msg.pack()

btn_encrypt = tk.Button(root, text="Şifrele", command=lambda: send_request("encrypt"))
btn_encrypt.pack(pady=5)

btn_decrypt = tk.Button(root, text="Deşifrele", command=lambda: send_request("decrypt"))
btn_decrypt.pack(pady=5)

tk.Label(root, text="Sonuç:").pack()
text_result = tk.Text(root, height=5, width=40)
text_result.pack()

root.mainloop()

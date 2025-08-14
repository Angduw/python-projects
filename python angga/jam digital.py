import tkinter as tk
import time

def update_time():
    current_time = time.strftime('%H:%M:%S')  # Format jam:menit:detik
    clock_label.config(text=current_time)
    clock_label.after(1000, update_time)  # Memperbarui setiap 1 detik

root = tk.Tk()
root.title("Jam Digital")

clock_label = tk.Label(root, font=('calibri', 40, 'bold'), background='black', foreground='white')
clock_label.pack(padx=20, pady=20)

update_time()  # Memulai fungsi untuk memperbarui waktu

root.mainloop()

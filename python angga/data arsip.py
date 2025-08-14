import zipfile
import os

def buat_arsip(nama_arsip, direktori_sumber):
    with zipfile.ZipFile(nama_arsip, 'w') as arsip:
        for folder, subfolders, files in os.walk(direktori_sumber):
            for file in files:
                arsip.write(os.path.join(folder, file), os.path.relpath(os.path.join(folder, file), direktori_sumber), compress_type=zipfile.ZIP_DEFLATED)

nama_arsip = 'arsip_saya.zip'  # Ganti dengan nama arsip yang diinginkan
direktori_sumber = 'folder_sumber'  # Ganti dengan direktori sumber yang ingin diarsipkan

buat_arsip(nama_arsip, direktori_sumber)
print(f'Arsip {nama_arsip} telah dibuat dari {direktori_sumber}')

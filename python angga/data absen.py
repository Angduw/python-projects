# Fungsi untuk menandai kehadiran siswa
def absen_siswa(nama_siswa, kelas):
    with open("absensi.txt", "a") as file:
        file.write(f"{nama_siswa},{kelas},Hadir\n")
    print(f"{nama_siswa} dari kelas {kelas} telah ditandai hadir.")

# Fungsi untuk melihat data absensi
def lihat_absensi():
    with open("absensi.txt", "r") as file:
        data = file.readlines()
        if data:
            print("Data Absensi Siswa:")
            for entry in data:
                nama, kelas, status = entry.split(",")
                print(f"Nama: {nama}, Kelas: {kelas}, Status: {status.strip()}")
        else:
            print("Belum ada data absensi.")

# Contoh penggunaan
while True:
    print("\nPilihan:")
    print("1. Tandai Kehadiran Siswa")
    print("2. Lihat Data Absensi")
    print("3. Keluar")
    choice = input("Masukkan pilihan (1/2/3): ")

    if choice == "1":
        nama = input("Masukkan nama siswa: ")
        kelas = input("Masukkan kelas siswa: ")
        absen_siswa(nama, kelas)
    elif choice == "2":
        lihat_absensi()
    elif choice == "3":
        print("Terima kasih, keluar dari program.")
        break
    else:
        print("Pilihan tidak valid. Silakan masukkan 1, 2, atau 3.")

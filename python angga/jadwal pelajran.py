# Membuat jadwal pelajaran menggunakan kamus (dictionary)
jadwal_pelajaran = {
    'Senin': ['Matematika', 'Bahasa Iggris','bahasa jepang','pai'],
    'Selasa': ['pemograman web', 'pemograman berbasis objek', 'model animasi 3d'],
    'Rabu': ['ui/ux design', 'kwh', 'pai'],
    'Kamis': ['pemograman berbasis objek', 'kwh'],
    'Jumat': ['bahasa indonesia', 'pemograman web'],
    'Sabtu': ['Libur'],
    'Minggu': ['Libur']
}

# Fungsi untuk menampilkan jadwal pelajaran berdasarkan hari
def tampilkan_jadwal(hari):
    if hari in jadwal_pelajaran:
        print(f"Jadwal pelajaran untuk hari {hari}:")
        pelajaran = jadwal_pelajaran[hari]
        for i, mata_pelajaran in enumerate(pelajaran, 1):
            print(f"{i}. {mata_pelajaran}")
    else:
        print("Maaf, hari tersebut tidak terdapat dalam jadwal.")

# Meminta input dari pengguna untuk menampilkan jadwal pelajaran
def main():
    while True:
        print("Selamat datang di program jadwal pelajaran!")
        print("Masukkan hari (e.g., Senin, Selasa, ... atau ketik 'selesai' untuk keluar):")
        hari = input("Masukkan hari: ").capitalize()

        if hari == 'Selesai':
            print("Terima kasih! Program telah selesai.")
            break
        elif hari not in jadwal_pelajaran:
            print("Hari yang dimasukkan tidak valid. Mohon masukkan hari yang benar.")
        else:
            tampilkan_jadwal(hari)

if __name__ == "__main__":
    main()

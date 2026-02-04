catatan = []
target_harian = {
    "durasi": 0,  # target durasi dalam menit
    "tercapai": False
}

def tambah_catatan():
    print("\n--- Tambah Catatan Belajar ---")
    
    # Meminta input dari pengguna
    mapel = input("Masukkan nama mapel: ")
    topik = input("Masukkan topik yang dipelajari: ")
    durasi = int(input("Masukkan durasi belajar (menit): "))
    
    # Membuat dictionary untuk satu catatan
    catatan_baru = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    
    # Menyimpan ke dalam list
    catatan.append(catatan_baru)
    
    print(f"✓ Catatan {mapel} berhasil ditambahkan!")

def lihat_catatan():
    print("\n--- Daftar Catatan Belajar ---")
    
    # Cek apakah ada data catatan
    if len(catatan) == 0:
        print("Belum ada catatan. Mulai tambahkan catatan belajar Anda! 📚")
        return
    
    # Menampilkan semua catatan dengan format rapi
    for nomor, item in enumerate(catatan, 1):
        print(f"\n{nomor}. Mapel: {item['mapel']}")
        print(f"   Topik: {item['topik']}")
        print(f"   Durasi: {item['durasi']} menit")

def total_waktu():
    print("\n--- Total Waktu Belajar ---")
    
    # Cek apakah ada data catatan
    if len(catatan) == 0:
        print("Belum ada catatan. Mulai tambahkan catatan belajar Anda! 📚")
        return
    
    # Menghitung total durasi
    total = sum(item['durasi'] for item in catatan)
    
    # Konversi ke jam dan menit
    jam = total // 60
    menit = total % 60
    
    # Tampilkan hasil
    print(f"Total waktu belajar: {total} menit")
    if jam > 0:
        print(f"Atau: {jam} jam {menit} menit")
    print(f"\nKamu sudah belajar dari {len(catatan)} catatan. Terus semangat! 💪")

def set_target():
    print("\n--- Set Target Harian ---")
    
    # Meminta input target durasi
    durasi_target = int(input("Masukkan target durasi belajar harian (menit): "))
    
    # Simpan target
    target_harian["durasi"] = durasi_target
    target_harian["tercapai"] = False
    
    print(f"✓ Target {durasi_target} menit berhasil ditetapkan!")

def lihat_target():
    print("\n--- Target Harian Anda ---")
    
    # Cek apakah target sudah ditetapkan
    if target_harian["durasi"] == 0:
        print("Belum ada target. Set target terlebih dahulu! 🎯")
        return
    
    # Hitung progress
    total = sum(item['durasi'] for item in catatan)
    target = target_harian["durasi"]
    progress = (total / target * 100) if target > 0 else 0
    
    # Tampilkan target dan progress
    print(f"Target harian: {target} menit")
    print(f"Sudah belajar: {total} menit")
    print(f"Progress: {progress:.1f}%")
    
    # Tampilkan status
    if total >= target:
        print(f"\n🎉 Selamat! Target tercapai!")
        target_harian["tercapai"] = True
    else:
        sisa = target - total
        print(f"\nSisa: {sisa} menit lagi untuk mencapai target 💪")

def ringkasan_mingguan():
    print("\n--- Ringkasan Mingguan ---")
    
    # Cek apakah ada data catatan
    if len(catatan) == 0:
        print("Belum ada catatan. Mulai tambahkan catatan belajar Anda! 📚")
        return
    
    # Hitung total per mapel menggunakan dictionary
    ringkasan = {}
    for item in catatan:
        mapel = item['mapel']
        durasi = item['durasi']
        
        # Jika mapel belum ada di ringkasan, tambahkan
        if mapel not in ringkasan:
            ringkasan[mapel] = 0
        
        # Tambahkan durasi ke mapel
        ringkasan[mapel] += durasi
    
    # Tampilkan ringkasan per mapel
    print("\nTotal waktu belajar per mapel:")
    total_keseluruhan = 0
    for nomor, (mapel, durasi) in enumerate(ringkasan.items(), 1):
        jam = durasi // 60
        menit = durasi % 60
        print(f"\n{nomor}. {mapel}: {durasi} menit", end="")
        if jam > 0:
            print(f" ({jam}j {menit}m)")
        else:
            print()
        total_keseluruhan += durasi
    
    # Tampilkan total keseluruhan
    jam_total = total_keseluruhan // 60
    menit_total = total_keseluruhan % 60
    print(f"\n{'='*40}")
    print(f"Total keseluruhan: {total_keseluruhan} menit", end="")
    if jam_total > 0:
        print(f" ({jam_total}j {menit_total}m)")
    else:
        print()
    
    # Tampilkan mapel dengan durasi terbanyak
    mapel_terbanyak = max(ringkasan, key=ringkasan.get)
    print(f"\n🏆 Mapel favorit: {mapel_terbanyak} ({ringkasan[mapel_terbanyak]} menit)")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Lihat progress target")
    print("6. Ringkasan mingguan")
    print("7. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target()
    elif pilihan == "5":
        lihat_target()
    elif pilihan == "6":
        ringkasan_mingguan()
    elif pilihan == "7":
        print("Terima kasih, terus semangat belajar! You did it! 🎉")
        break
    else:
        print("Pilihan tidak valid")

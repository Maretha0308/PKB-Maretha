# ==========================================
# PROYEK BELAJAR: APLIKASI KASIR SEDERHANA
# ==========================================

# 1. Database Menu/Barang menggunakan Dictionary
daftar_menu = {
    "1": {"nama": "Kopi Hitam", "harga": 10000},
    "2": {"nama": "Es Teh Manis", "harga": 5000},
    "3": {"nama": "Nasi Goreng", "harga": 20000},
    "4": {"nama": "Mie Goreng", "harga": 15000},
    "5": {"nama": "Kentang Goreng", "harga": 12000}
}

# 2. List kosong untuk menyimpan pesanan pembeli
keranjang_belanja = []

def tampilkan_menu():
    """Fungsi untuk menampilkan daftar menu yang tersedia"""
    print("\n" + "="*35)
    print("         WARUNG MAKAN SIMPEL        ")
    print("="*35)
    print(f"{'Kode':<6} | {'Nama Menu':<18} | {'Harga':<10}")
    print("-"*35)
    for kode, detail in daftar_menu.items():
        print(f"[{kode}]   | {detail['nama']:<18} | Rp {detail['harga']:,}")
    print("="*35)

def hitung_total_belanja():
    """Fungsi untuk menghitung total biaya belanja di keranjang"""
    total = 0
    for item in keranjang_belanja:
        total += item['subtotal']
    return total

# 3. Main Program Loop (Perulangan Utama)
while True:
    tampilkan_menu()
    print("\nPilihan Menu Utama:")
    print("1. Tambah Barang ke Keranjang")
    print("2. Lihat Keranjang Belanja")
    print("3. Bayar / Checkout")
    print("4. Keluar Aplikasi")
    
    pilihan = input("Pilih menu (1-4): ")

    # Fitur 1: Tambah Barang
    if pilihan == "1":
        kode_barang = input("Masukkan kode menu yang ingin dibeli: ")
        
        # Validasi apakah kode barang ada di daftar menu
        if kode_barang in daftar_menu:
            barang_terpilih = daftar_menu[kode_barang]
            
            # Input jumlah barang dengan handling error jika bukan angka
            try:
                jumlah = int(input(f"Mau beli berapa {barang_terpilih['nama']}? : "))
                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0!")
                    continue
            except ValueError:
                print("Error: Harap masukkan angka yang valid!")
                continue
            
            # Hitung subtotal dan masukkan ke keranjang
            subtotal = barang_terpilih['harga'] * jumlah
            item_keranjang = {
                "nama": barang_terpilih['nama'],
                "harga": barang_terpilih['harga'],
                "jumlah": jumlah,
                "subtotal": subtotal
            }
            keranjang_belanja.append(item_keranjang)
            print(f"✔ Berhasil menambahkan {jumlah} {barang_terpilih['nama']} ke keranjang.")
        else:
            print("❌ Kode menu tidak ditemukan!")

    # Fitur 2: Lihat Keranjang
    elif pilihan == "2":
        if len(keranjang_belanja) == 0:  # Jika keranjang kosong
            print("\n🛒 Keranjang belanja Anda masih kosong.")
        else:
            print("\n" + "-"*45)
            print("            ISI KERANJANG ANDA            ")
            print("-"*45)
            for index, item in enumerate(keranjang_belanja, 1):
                print(f"{index}. {item['nama']} x{item['jumlah']} = Rp {item['subtotal']:,}")
            print("-"*45)
            print(f"Total Sementara: Rp {hitung_total_belanja():,}")

    # Fitur 3: Proses Pembayaran (Checkout)
    elif pilihan == "3":
        if len(keranjang_belanja) == 0:
            print("❌ Keranjang masih kosong! Belum bisa checkout.")
            continue
            
        total_bayar = hitung_total_belanja()
        print(f"\nTotal yang harus dibayar: Rp {total_bayar:,}")
        
        # Proses input uang kembalian
        try:
            uang_dibayar = int(input("Masukkan jumlah uang tunai: Rp "))
            if uang_dibayar < total_bayar:
                print("❌ Uang Anda tidak cukup untuk membayar belanjaan ini!")
            else:
                kembalian = uang_dibayar - total_bayar
                
                # Cetak Struk Belanjaan Singkat
                print("\n" + "="*40)
                print("           NOTA PEMBAYARAN DIKASIR         ")
                print("="*40)
                for item in keranjang_belanja:
                    print(f"{item['nama']:<20} x{item['jumlah']:<3} Rp {item['subtotal']:,}")
                print("-"*40)
                print(f"Total Belanja : Rp {total_bayar:,}")
                print(f"Uang Tunai    : Rp {uang_dibayar:,}")
                print(f"Kembalian     : Rp {kembalian:,}")
                print("="*40)
                print("      Terima kasih telah berbelanja!      \n")
                
                # Reset keranjang belanja setelah sukses bayar
                keranjang_belanja.clear()
        except ValueError:
            print("❌ Input salah! Proses checkout dibatalkan.")

    # Fitur 4: Keluar Program
    elif pilihan == "4":
        print("\nTerima kasih! Sampai jumpa lagi.")
        break
        
    else:
        print("❌ Pilihan menu tidak valid. Silakan pilih 1-4.")

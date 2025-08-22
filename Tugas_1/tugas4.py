def thx(nama):
    return f"Terima kasih, {nama} sudah berbelanja di Coffee Shop Bahagia!"

nama_pelanggan = input("Masukkan nama pelanggan: ")
pesan_terima_kasih = thx(nama_pelanggan)
total_kopi = 36001.0
print(f"\n{'*'*25}\n{pesan_terima_kasih}\n{'*'*25}\nTotal Kopi Pagi adalah Rp{total_kopi}")
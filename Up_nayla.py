# Aplikasi Pembayaran Parkir Kendaraan Kampus

BATAS_JAM = 5
BIAYA_TAMBAHAN = 5000

jumlah = int(input("Berapa kendaraan yang akan dihitung? "))
total_semua = 0

for i in range(1, jumlah + 1):
    print(f"\n=== Kendaraan ke-{i} ===")

    # 1. Input data
    jenis = input("Jenis kendaraan (sepeda motor/mobil/bus): ").lower()
    lama = int(input("Lama parkir (jam): "))

    # 2. Pilih tarif
    if jenis == "sepeda motor":
        tarif = 2000
    elif jenis == "mobil":
        tarif = 5000
    elif jenis == "bus":
        tarif = 10000
    else:
        print("Jenis kendaraan tidak dikenal!")
        continue

    # 3. Hitung biaya
    biaya = tarif * lama

    # 4. Cek biaya tambahan
    if lama > BATAS_JAM:
        tambahan = BIAYA_TAMBAHAN
    else:
        tambahan = 0

    total = biaya + tambahan
    total_semua += total

    # 6. Tampilkan hasil
    print("\n------- STRUK PARKIR -------")
    print(f"Jenis Kendaraan : {jenis.title()}")
    print(f"Lama Parkir     : {lama} jam")
    print(f"Tarif per jam   : Rp{tarif:,}")
    print(f"Biaya Parkir    : Rp{biaya:,}")
    print(f"Biaya Tambahan  : Rp{tambahan:,}")
    print(f"TOTAL BAYAR     : Rp{total:,}")
    print("----------------------------")

print(f"\nTotal pendapatan seluruh kendaraan: Rp{total_semua:,}")

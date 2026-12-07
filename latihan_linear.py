def linear_search (daftar_data, target):
    panjang_data = len(daftar_data)
    langkah = 0

    for index in range (panjang_data):
        langkah += 1
        if daftar_data[index] == target:
            print ("jumlah langkah:", langkah)
            return index
    print ("jumlah langkah:", langkah)
    return print("Data Tidak Ada")

antrian = [8, 2, 1, 4, 7, 5, 3, 6]
angka = int(input("masukkan target :"))
cari = linear_search(antrian, angka)
print("posisi index ke: ", cari)

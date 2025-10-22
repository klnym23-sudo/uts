setoran1 = int(input("Masukkan setoran minggu ke-1: "))
setoran2 = int(input("Masukkan setoran minggu ke-2: "))
setoran3 = int(input("Masukkan setoran minggu ke-3: "))

if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid")
else:
    
    total = setoran1 + setoran2 + setoran3
    print("Total setoran:", total)

    
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else: 
        print("Kategori: Tinggi")
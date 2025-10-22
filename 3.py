# Studi kasus: Fungsi ongkir RapidSend

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung total ongkos kirim berdasarkan kota, berat, dan asuransi.
    """
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia"

    total = tarif_dasar[kota] + (2000 * berat_kg)
    if asuransi:
        total += 3000
    return total


# Contoh pemanggilan fungsi
print(hitung_ongkir(5, "Jakarta"))           # tanpa asuransi
print(hitung_ongkir(2, "Surabaya", True))    # dengan asuransi

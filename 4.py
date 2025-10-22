# Data jadwal disimpan dalam bentuk list of dictionary
jadwal = [
    {"hari": "Senin", "mata_kuliah": "Algoritma", "jam": "08.00 - 09.40"},
    {"hari": "Selasa", "mata_kuliah": "Basis Data", "jam": "10.00 - 11.40"},
    {"hari": "Rabu", "mata_kuliah": "Pemrograman Python", "jam": "13.00 - 14.40"},
    {"hari": "Kamis", "mata_kuliah": "Jaringan Komputer", "jam": "08.00 - 09.40"},
    {"hari": "Jumat", "mata_kuliah": "Sistem Operasi", "jam": "09.00 - 10.40"}
]

def jadwal_hari(hari):
    # Fungsi mencari jadwal berdasarkan hari
    # Pencarian dilakukan dengan mengecek satu per satu isi list
    for item in jadwal:
        if item["hari"].lower() == hari.lower():
            return f"{item['hari']}: {item['mata_kuliah']} ({item['jam']})"
    return "Jadwal tidak ditemukan."

# Contoh pemanggilan fungsi
print(jadwal_hari("Rabu"))
print(jadwal_hari("Minggu"))

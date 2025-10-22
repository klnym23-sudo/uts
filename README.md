[README_UTS.md](https://github.com/user-attachments/files/23049710/README_UTS.md)

Repositori ini berisi jawaban dan implementasi untuk  mata kuliah Pemrograman Python  
Setiap soal dirancang untuk melatih kemampuan dasar–menengah Python, mulai dari *environment setup*, struktur kontrol, fungsi, struktur data, hingga file handling dan logging.

---

---

## Soal 1 — Menjalankan Proyek & Rapikan Kode

Tujuan: Membuat dan mengaktifkan *virtual environment*, memasang library, dan menjalankan file Python.

### 💻 Perintah yang digunakan:
```bash
python -m venv venv
source venv/Scripts/activate   # (Windows)
# atau
source venv/bin/activate       # (Linux/Mac)
pip install "requests==2.*"
python kasir.py
```

### ✨ Perbaikan kode mini:
Sebelum:
```python
rate=1.1;def hitung(x):return x*rate
```

Sesudah:
```python
rate = 1.1

def hitung(x):
    return x * rate
```

---

## 🧮 Soal 2 — Input Sederhana & If-Else

```python
a = int(input("Setoran minggu 1: "))
b = int(input("Setoran minggu 2: "))
c = int(input("Setoran minggu 3: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Input tidak valid.")
else:
    total = a + b + c
    if total < 300000:
        print("Kategori: rendah")
    elif total < 600000:
        print("Kategori: sedang")
    else:
        print("Kategori: tinggi")
```

---

## 🚚 Soal 3 — Fungsi & Parameter Bawaan

```python
tarif_dasar = {"Jakarta": 10000, "Bandung": 12000, "Surabaya": 15000}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Menghitung total ongkir dengan opsi asuransi"""
    if kota not in tarif_dasar:
        return "Kota tidak terdaftar."
    total = tarif_dasar[kota] + 2000 * berat_kg
    if asuransi:
        total += 3000
    return total

# Contoh pemanggilan
print(hitung_ongkir(2, "Jakarta"))
print(hitung_ongkir(3, "Bandung", True))
```

---

## 🗓️ Soal 4 — Data Jadwal dengan List/Dict

```python
jadwal = [
    {"hari": "Senin", "mata_kuliah": "Algoritma", "jam": "08.00 - 09.40"},
    {"hari": "Selasa", "mata_kuliah": "Basis Data", "jam": "10.00 - 11.40"},
    {"hari": "Rabu", "mata_kuliah": "Pemrograman Python", "jam": "13.00 - 14.40"}
]

def jadwal_hari(hari):
    for item in jadwal:
        if item["hari"].lower() == hari.lower():
            return f"{item['hari']}: {item['mata_kuliah']} ({item['jam']})"
    return "Jadwal tidak ditemukan."
```

📝 **Penjelasan:**  
Fungsi mencari dengan **mengecek satu per satu isi list** menggunakan perulangan `for`.

---

## 📊 Soal 5 — File CSV/JSON + Try/Except + Logging Sederhana

- Membuat folder `data/`
- Menulis `presensi.csv` (3 baris data)
- Membaca CSV dan menghitung total/persentase hadir
- Menyimpan `ringkasan.json`
- Logging aktivitas INFO/ERROR

Library Digunakan
`os`, `csv`, `json`, `logging`

 Hasil JSON
```json
{
    "total_mahasiswa": 3,
    "hadir": 2,
    "persentase_hadir": "66.67%"
}
```

---

## ⚙️ Catatan Umum
- Semua program dapat dijalankan langsung di terminal Python 3.x.  
- Gunakan `venv` jika ingin lingkungan terpisah.  
- Setiap soal disusun modular dalam folder masing-masing.  
- Semua kode telah menggunakan format penulisan sesuai standar PEP8.

---

Nama:Pratama Nur H
Kelas: TI23A5  
Mata Kuliah: Pemrograman Python  
Dosen: Triyono, S.Kom  

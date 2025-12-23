import requests
from tabulate import tabulate # Untuk membuat tabel yang rapi

# --- KONFIGURASI API ---
# Endpoint yang dipilih: Semua negara, dengan bidang terbatas agar respons lebih ringan.
# Bidang yang diambil: Nama, Ibu Kota, Wilayah (Region), Populasi, dan Luas Wilayah (Area).
URL_API = "https://restcountries.com/v3.1/all?fields=name,capital,region,population,area"

# --- FUNGSI PENGAMBIL DATA API (Wajib 1: HTTP GET & JSON) ---
def ambil_data_negara(url):
    """
    Mengambil data JSON dari REST Countries API, dengan penanganan kesalahan jaringan.
    """
    print("Memuat data dari API...")
    try:
        # Melakukan permintaan HTTP GET dengan timeout
        respons = requests.get(url, timeout=10)
        
        # Memeriksa status respons (200 OK)
        if respons.status_code == 200:
            # Mengurai JSON dari respons
            data_json = respons.json()
            print("Data berhasil dimuat.")
            return data_json
        else:
            print(f"🚨 Gagal mengambil data. Kode Status: {respons.status_code}")
            return None
    except requests.exceptions.Timeout:
        print("🚨 Gagal koneksi: Waktu permintaan habis (Timeout).")
        return None
    except requests.exceptions.RequestException as e:
        print(f"🚨 Gagal koneksi: Terjadi kesalahan jaringan. ({e})")
        return None

# --- FUNGSI PEMROSESAN & TAMPILAN (Wajib 2 & 3: Membaca JSON & Tampilkan Tabel) ---
def format_data_untuk_tabel(daftar_negara):
    """
    Memformat data negara dari JSON menjadi daftar data yang siap ditampilkan.
    Termasuk perbaikan penanganan data 'capital' (ibu kota) yang mungkin None.
    """
    data_tabel = []
    
    for idx, negara in enumerate(daftar_negara):
        nama_umum = negara.get('name', {}).get('common', 'N/A')
        
        # PERBAIKAN: Penanganan 'capital' yang mungkin None atau list kosong.
        kapital_data = negara.get('capital')
        ibu_kota = 'N/A'
        
        # Cek apakah kapital_data adalah list dan tidak kosong
        if isinstance(kapital_data, list) and kapital_data:
            ibu_kota = kapital_data[0]
        
        wilayah = negara.get('region', 'N/A')
        
        # Memformat angka populasi dan luas wilayah agar mudah dibaca
        populasi = f"{negara.get('population', 0):,}".replace(",", ".")
        luas_wilayah = f"{negara.get('area', 0):,}".replace(",", ".")
        
        data_tabel.append([
            idx + 1,
            nama_umum,
            ibu_kota,
            wilayah,
            populasi,
            luas_wilayah + " km²"
        ])
    return data_tabel

def tampilkan_tabel(judul, data_tabel):
    """
    Menampilkan data yang telah diformat dalam bentuk tabel di terminal.
    """
    header = ["No", "Nama Negara", "Ibu Kota", "Wilayah", "Populasi (jiwa)", "Luas Wilayah"]
    print("\n" + "="*85)
    print(f"🌍 {judul}")
    print("="*85)
    
    if data_tabel:
        print(tabulate(data_tabel, headers=header, tablefmt="fancy_grid"))
    else:
        print("Data kosong atau tidak ditemukan.")
        
    print("="*85 + "\n")

# --- FITUR TAMBAHAN (Wajib 4: Input Pengguna & Penyaringan Data) ---
def fitur_filter_berdasarkan_wilayah(data_negara):
    """
    Meminta input pengguna untuk nama wilayah, lalu memfilter dan 
    menampilkan negara-negara yang berada di wilayah tersebut.
    """
    while True:
        wilayah_input = input("Masukkan nama Wilayah untuk difilter (contoh: Asia, Europe, Africa) atau ketik 'batal' untuk kembali: ").strip()
        
        if wilayah_input.lower() == 'batal':
            return
            
        if not wilayah_input:
            print("Input tidak boleh kosong.")
            continue
            
        # Mengkapitalisasi input untuk mencocokkan format data API (misal: 'asia' menjadi 'Asia')
        wilayah_filter = wilayah_input.capitalize()
        
        # Melakukan filtering data
        negara_terfilter = [
            negara for negara in data_negara 
            if negara.get('region') == wilayah_filter
        ]
        
        if negara_terfilter:
            data_tabel = format_data_untuk_tabel(negara_terfilter)
            judul = f"Daftar Negara di Wilayah '{wilayah_filter}' ({len(negara_terfilter)} Negara)"
            tampilkan_tabel(judul, data_tabel)
            break
        else:
            print(f"❌ Wilayah '{wilayah_input}' tidak ditemukan atau tidak ada negara di wilayah tersebut dalam data.")

# --- PROGRAM UTAMA ---
def main():
    """
    Fungsi utama program. Mengatur alur eksekusi dan menu pengguna.
    """
    # 1. Ambil data dari API
    data_negara = ambil_data_negara(URL_API)

    if not data_negara:
        print("\nProgram dihentikan karena gagal memuat data.")
        return

    # 2. Loop Menu Utama
    while True:
        print("\n=== Pilihan Aksi Data Negara ===")
        print("1. Tampilkan Semua Negara (Total Data: {})".format(len(data_negara)))
        print("2. 🔎 Filter Negara Berdasarkan Wilayah (Fitur Tambahan)")
        print("3. Keluar dari Program")
        print("--------------------------------")
        
        pilihan = input("Masukkan pilihan Anda (1/2/3): ").strip()

        if pilihan == '1':
            # Tampilkan semua data (Fitur Wajib)
            data_tabel = format_data_untuk_tabel(data_negara)
            tampilkan_tabel("Daftar Semua Negara di Dunia", data_tabel)
            
        elif pilihan == '2':
            # Filter data berdasarkan Wilayah (Fitur Tambahan Wajib)
            fitur_filter_berdasarkan_wilayah(data_negara)
            
        elif pilihan == '3':
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break
            
        else:
            print("Pilihan tidak valid. Silakan masukkan 1, 2, atau 3.")

# BLOK EKSEKUSI UTAMA PYTHON
if __name__ == "__main__":
    main()
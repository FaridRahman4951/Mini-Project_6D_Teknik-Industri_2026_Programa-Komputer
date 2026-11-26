import csv
import os

NAMA_FILE = r"C:\Users\USER\Downloads\Mini_Project_6D\data_transportasi_publik_jakarta.csv"

KOLOM_WAJIB = ["trip_id", "transit_mode", "origin_station", "destination_station","scheduled_duration_minutes", "actual_duration_minutes",
    "delay_minutes", "ticket_fare_idr", "peak_hour_category","transit_efficiency_index", "crowding_discomfort_score","fare_to_speed_ratio", "service_reliability_tier"]

KOLOM_ANGKA = ["scheduled_duration_minutes", "actual_duration_minutes","delay_minutes", "ticket_fare_idr","transit_efficiency_index", "crowding_discomfort_score","fare_to_speed_ratio"]

KRITERIA = {"1": ("Waktu perjalanan", "actual_duration_minutes", "cost"),"2": ("Biaya perjalanan", "ticket_fare_idr", "cost"),"3": ("Keterlambatan", "delay_minutes", "cost"),"4": ("Efisiensi transportasi", "transit_efficiency_index", "benefit"),"5": ("Kenyamanan/kepadatan", "crowding_discomfort_score", "cost")}

def tampilkan_cover():
    print("=" * 75)
    print()
    print("                         MINI PROJECT")
    print("                    PEMROGRAMAN KOMPUTER")
    print()
    print("       SISTEM REKOMENDASI TRANSPORTASI PUBLIK DI JAKARTA")
    print("       BERDASARKAN STASIUN ASAL DAN TUJUAN")
    print("                    MENGGUNAKAN PYTHON")
    print()
    print()
    print("                              OLEH")
    print("                          KELOMPOK 6D")
    print()
    print("                            ANGGOTA:")
    print("            Farid Rahman                   2610932019")
    print("            Meisya Khalista Mayari         2610933009")
    print("            Gallant Habiburrahman Almadina 2610933033")
    print("            Shaniya Roliya Rizky           2610933045")
    print()
    print("                       ASISTEN PEMBIMBING:")
    print("                       Kurnia Rahmat Ilahi")
    print("                          Faiza Mumtaz")
    print()
    print("                         DOSEN PENGAMPU:")
    print("                    Ikhwan Arief, S.T., M.Sc")
    print()
    print("            LABORATORIUM SISTEM INFORMASI DAN KEPUTUSAN")
    print("                    DEPARTEMEN TEKNIK INDUSTRI")
    print("                         FAKULTAS TEKNIK")
    print("                       UNIVERSITAS ANDALAS")
    print("                               2026")
    print()
    print("=" * 75)

def baca_file():
    if not os.path.exists(NAMA_FILE):
        print("File tidak ditemukan. Periksa kembali lokasi file.")
        return None
    if not os.path.isfile(NAMA_FILE) or not os.access(NAMA_FILE, os.R_OK):
        print("File tidak dapat dibaca.")
        return None
    with open(NAMA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        pembaca = csv.DictReader(file)
        if not pembaca.fieldnames:
            print("File kosong atau tidak memiliki header.")
            return None
        hilang = [k for k in KOLOM_WAJIB if k not in pembaca.fieldnames]
        if hilang:
            print("Kolom CSV tidak lengkap:", ", ".join(hilang))
            return None
        data = list(pembaca)
    if not data:
        print("Tidak ada data pada file CSV.")
        return None

    id_ditemukan = set()
    data_valid = []
    jumlah_dilewati = 0

    for nomor, baris in enumerate(data, start=2):
        masalah_baris = []


        kolom_kosong = [
            kolom for kolom in KOLOM_WAJIB
            if not str(baris.get(kolom, "")).strip()
        ]
        for kolom in kolom_kosong:
            masalah_baris.append(f"Baris {nomor}: {kolom} kosong.")

        trip_id = str(baris.get("trip_id", "")).strip()
        if trip_id:
            if trip_id in id_ditemukan:
                masalah_baris.append(f"Baris {nomor}: trip_id duplikat.")
            else:
                id_ditemukan.add(trip_id)

        for kolom in KOLOM_ANGKA:
            nilai = angka(baris.get(kolom, ""))
            if nilai is None:
                if kolom not in kolom_kosong:
                    masalah_baris.append(
                        f"Baris {nomor}: {kolom} bukan angka valid."
                    )
            elif nilai < 0:
                masalah_baris.append(
                    f"Baris {nomor}: {kolom} tidak boleh negatif."
                )

        for kolom in ["transit_efficiency_index", "crowding_discomfort_score"]:
            nilai = angka(baris.get(kolom, ""))
            if nilai is not None and not 0 <= nilai <= 10:
                masalah_baris.append(
                    f"Baris {nomor}: {kolom} harus bernilai 0-10."
                )

        jadwal = angka(baris.get("scheduled_duration_minutes", ""))
        aktual = angka(baris.get("actual_duration_minutes", ""))
        terlambat = angka(baris.get("delay_minutes", ""))
        if None not in (jadwal, aktual, terlambat):
            if round(aktual - jadwal, 2) != round(terlambat, 2):
                masalah_baris.append(
                    f"Baris {nomor}: nilai delay tidak sesuai."
                )

        if masalah_baris:
            jumlah_dilewati += 1
            print(f"Baris {nomor} dilewati karena data tidak valid:")
            for item in masalah_baris:
                print("-", item)
            continue

        data_valid.append(baris)

    if not data_valid:
        print("Tidak ada data valid yang dapat diproses.")
        print(f"Jumlah baris yang dilewati: {jumlah_dilewati}.")
        return None

    if jumlah_dilewati > 0:
        print(f"Ditemukan {jumlah_dilewati} baris yang kosong atau tidak valid.")
        print(f"{len(data_valid)} baris valid akan tetap diproses.")
    else:
        print("Seluruh data valid.")

    return data_valid

def angka(nilai):
    teks = str(nilai).strip()
    if not teks:
        return None
    bersih = teks[1:] if teks.startswith("-") else teks
    if not bersih or bersih.count(".") > 1:
        return None
    if not bersih.replace(".", "").isdigit():
        return None
    return float(teks)

def pilih_item(daftar, judul):
    if not daftar:
        print("Pilihan tidak tersedia.")
        return None
    print("\n" + judul)
    for nomor, item in enumerate(daftar, start=1):
        print(f"{nomor}. {item}")
    while True:
        pilihan = input("Pilih nomor: ").strip()
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar):
            return daftar[int(pilihan) - 1]
        print("Input tidak valid. Silakan pilih nomor yang tersedia.")

def pilih_fokus_dan_bobot():
    daftar_bobot = {
        "1": {"1": 0.20, "2": 0.20, "3": 0.20, "4": 0.20, "5": 0.20},
        "2": {"1": 0.15, "2": 0.50, "3": 0.15, "4": 0.10, "5": 0.10},
        "3": {"1": 0.50, "2": 0.15, "3": 0.20, "4": 0.10, "5": 0.05},
        "4": {"1": 0.10, "2": 0.10, "3": 0.10, "4": 0.35, "5": 0.35}}
    
    print("\\nPILIH FOKUS PERJALANAN (boleh memilih lebih dari satu)")
    print("1. Seimbang")
    print("2. Biaya termurah")
    print("3. Waktu tercepat")
    print("4. Kenyamanan")
    print("Contoh pilihan gabungan: 2,3")
    while True:
        masukan = input("Pilihan: ").strip().replace(" ", "")
        pilihan = masukan.split(",")
        if pilihan and all(p in ["1", "2", "3", "4"] for p in pilihan):
            fokus = list(dict.fromkeys(pilihan))
            bobot = {
                k: sum(daftar_bobot[f][k] for f in fokus) / len(fokus)
                for k in KRITERIA
            }
            return fokus, bobot
        print("Pilihan salah. Masukkan nomor 1-4 dan pisahkan dengan koma.")

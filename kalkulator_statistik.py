# Nama : Rafi Al Musa 
# NIM  : 245150707111026

def dapatkan_list_angka():
    input_str = input("Masukkan daftar angka (pisahkan dengan koma): ")
    
    string_angka_list = input_str.split(',')
    
    list_angka_final = []
    for s in string_angka_list:
        s_bersih = s.strip()
        
        if not s_bersih:
            continue
            
        try:
            list_angka_final.append(int(s_bersih))
        except ValueError:
            try:
                list_angka_final.append(float(s_bersih))
            except ValueError:
                print(f"(Info: Input '{s_bersih}' diabaikan karena bukan angka)")
                
    return list_angka_final


def hitung_statistik(angka_list):
    if not angka_list:
        return 0, 0, 0, 0, 0, 0

    total = len(angka_list)
    rata_rata = sum(angka_list) / total
    maksimum = max(angka_list)
    minimum = min(angka_list)
    
    jumlah_genap = 0
    jumlah_ganjil = 0
    
    for angka in angka_list:
        if angka % 2 == 0:
            jumlah_genap += 1
        elif angka % 2 == 1: 
            jumlah_ganjil += 1
            
    return rata_rata, maksimum, minimum, total, jumlah_genap, jumlah_ganjil


def tampilkan_hasil(rata, maks, mins, total, genap, ganjil):
    print("\n Hasil Statistik")
    print(f"Rata-rata: {rata}")
    print(f"Maksimum: {maks}")
    print(f"Minimum: {mins}")
    print(f"Jumlah angka: {total}")
    print(f"Angka genap: {genap}")
    print(f"Angka ganjil: {ganjil}")


def main():
    list_angka = dapatkan_list_angka()
    
    if not list_angka:
        print("Tidak ada data yang valid untuk dihitung. Program berhenti.")
        return
    
    rata, maks, mins, total, genap, ganjil = hitung_statistik(list_angka)
    
    tampilkan_hasil(rata, maks, mins, total, genap, ganjil)


if __name__ == "__main__":
    main()
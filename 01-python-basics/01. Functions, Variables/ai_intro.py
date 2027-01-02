def hitung_target_mingguan(jam_harian, jam_mingguan=6):
    return jam_harian * jam_mingguan


def main():
    """ nama = input("siapa nama anda? ").strip().title()
    usia = int(input("berapa usia anda? "))
    topik = input("apa bahasa pemograman yang anda pelajari kali ini?").strip().lower() """
    jam_harian = float(input("target durasi hari ini? "))

    total_mingguan = hitung_target_mingguan(jam_harian)

    #print (f"halo {nama}, anda berusia {usia}, hari ini anda akan belajar {topik}, {jam_harian:.0f} perhari dan {total_mingguan:,1f} perminggu")
    print (f'{jam_harian:.0f},{total_mingguan:.1f}') # 1 f adalah 1 digit di belakang koma

main()

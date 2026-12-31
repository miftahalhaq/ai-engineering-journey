nama_kursus = input("silahkan masukan nama kursus anda?").strip().title()
total_durasi_kursus = float(input("berapa lama total durasinya?"))
jam_belajar_perhari = float(input("berapa lama durasi belajar perhari"))


def hitung_hari(total_jam, jam_perhari):
    total_jam = total_durasi_kursus
    jam_perhari = jam_belajar_perhari
    return total_jam / jam_perhari


print(
    f"anda sedang belajar {nama_kursus} dengan total durasi kursus {total_durasi_kursus:.0f}"
)
print(
    f"anda akan belajar {jam_belajar_perhari:.0f} jam per hari dan akan memakan {hitung_hari(total_durasi_kursus, jam_belajar_perhari):.2f} hari"
)

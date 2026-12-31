def main():
    jam_belajar_mingguan = float(
        input("masukan berapa jam anda belajar setiap minggunya: ")
    )
    nilai_kuis = float(input("berapa nilai kuis anda: "))
    gpu_access = input("apakah anda punya gpu (ya/tidak): ").strip().lower()

    print(cek_kesiapan(jam_belajar_mingguan, nilai_kuis, gpu_access))


def cek_kesiapan(jam, nilai, gpu):
    if nilai >= 80 and jam >= 10 and gpu == "ya":
        return "ready to launch pyTorch in local device"
    elif nilai >= 80 and jam >= 10 and gpu == "tidak":
        return "you can use google colab or kaggle gpu free"
    elif nilai >= 60 or jam >= 8:
        return "almost, try again"
    else:
        return "you need to learn python before step up to machine learning"


if __name__ == "__main__":
    main()

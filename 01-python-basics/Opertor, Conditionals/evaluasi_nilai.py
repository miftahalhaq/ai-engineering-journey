def tentukan_status(nilai):
    if 85 <= nilai <= 100:
        return "hebat, anda lulus"
    elif 70 <= nilai <= 85:
        return "baik, anda lulus"
    elif 50 <= nilai <= 70:
        return "cukup, lulus bersyarat"
    elif 0 <= nilai <= 0:
        return "anda tidak lulus"
    else:
        return "nilai tidak valid"


def main():
    print("sistem evaluasi belajar")
    modul = input("nama pelajaran yang akan dievaluasi ").strip().title()
    nilai = float(input("masukan nilai anda (0-100) "))

    status = tentukan_status(nilai)
    print(f"\nnama modul : {modul}")
    print(f"nilai anda : {nilai:.0f}")
    print(f"status : {status}")


if __name__ == "__main__":
    main()

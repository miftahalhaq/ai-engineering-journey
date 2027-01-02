def main() -> None:
    kode_nilai: tuple[str, ...] = ("AA", "BB", "CC", "DD")  # nilai tidak bisa diubah
    print("kode nilai: ", kode_nilai)

    users : list[str] = ["mehmet", "ahmet", "bagas"]
    users.append("budi")
    print("daftar user")
    for urutan, nama in enumerate(users, start=1):
        print(f"{urutan}. {nama}")

    wordset1 = {"python", "javascript", "sql", "ai"}
    wordset2 = {"python", "java", "html", "sql"}
    print("gabungan(union):", wordset1 | wordset2)
    print("irisan(intersect):", wordset1 & wordset2)

    kontak: dict[str, str] = {"ahmet": "user1", "mehmet": "user2"}

    print("ahmet:", kontak.get("ahmet", "ga ada bos"))
    print("udin:", kontak.get("udin", "ga ada bos"))

    database_user: list[dict] = [
        {"nama": "mehmet", "status": "user", "grade": "AA"},
        {"nama": "ahmet", "status": "seller", "grade": "BB"},
        {"nama": "budi", "status": None, "grade": "CC"},
        {"nama": "agus", "status": "user", "grade": None},
    ]

    print("list of database")
    for user in database_user:
        status = user.get("status") or "data tidak ditemukan"
        grade = user.get("grade") or "-"
        print(f'{user.get('nama')} adalah seorang {status} dengan grade {grade}')

if __name__ == "__main__":
    main()
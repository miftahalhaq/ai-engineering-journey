def demo_while_dan_validasi() -> int:  # ->return function harus int
    while True:
        angka = int(input("masukan angka positif: "))
        if angka <= 0:
            print("angka harus lebih dari 0")
            continue
        return angka


def demo_for_dan_range(n: int) -> None:  # none sama dengan null/undefined
    print("\n __for loop dengan range__")
    for _ in range(n):
        print(f"cek looping ke {n}")

    print("cihuyy\n" * n, end="coba")  # end: pesan akhir ketika looping selesai


def print_row(width: int) -> None:
    print("#" * width)


def demo_nested_loop(size: int) -> None:
    print(f"\n nested loop (manual {size} x {size})")
    for _ in range(size):
        for _ in range(size):
            print("$", end="")
        print()

    print(f"\n proyeksi dengan print_row ({size} x {size})")
    for _ in range(size):
        print_row(size)


def main() -> None:
    n = demo_while_dan_validasi()
    demo_for_dan_range(n)
    demo_nested_loop(n)


if __name__ == "__main__":
    main()

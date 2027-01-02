# nilai = int(input("masukan nilai anda"))

# IF
"""if nilai > 90:
    print("A")
elif nilai > 70:
    print("B")
elif nilai > 50:
    print("C")
elif nilai > 30:
    print("D")
else:
    print ("E")"""

""" if 80 <= nilai <= 100: #chained comparison
    print("hebat euy")
else:
    print("coba lagi") """

""" jam_tidur = int(input('tidur berapa jam mas? '))
kopi = True

if jam_tidur >= 7 and not kopi: #kopi harus false
    print ('seger tanpa kopi')
elif jam_tidur < 6 or kopi:
    print ('seger cuma harus banyak minum') """


""" def genap(angka):
    return angka % 2 == 0 #apabila angka dibagi dua sisanya 0, % simbol modular


def main():
    x = int(input("masukan angka "))
    if genap(x):
        print(f"{x} adalah genap")
    else:
        print(f"{x} adalah ganjil")


if __name__ == "__main__":
    main() """

#match untuk case banyak ==
topik = input ("pilih topik (pyhton / data / ml)").strip().lower()

match topik:
    case "python":
        print('anda belajar python')
    case "data" | "sql": # | setara dengan or
        print('anda belajar data')
    case "ml":
        print('anda belajar machine language')
    case _: #kondisi input selain dari yang diinginkan
        print('topik yang anda inginkan tidak ada')
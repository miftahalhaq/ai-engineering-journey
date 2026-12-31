""" print("halo")
print("test", "123" + "eaa")  # koma otomatis ngasih spasi, kalo plus cuma misahin

#nama = input("kenapa hebat")

#print("soalnya saya", nama)
#print(f"soalnya saya {nama}") #input variable dimasukin ke dalam string, harus pake f di awal

namaLengkap = input ('nama lengkap anda:').title().strip()
#.upper(GEDE)  .lower(kecil)  .title(Capital) .strip(ngilangin spasi di awal dan di akhir)
print (f'halo, {namaLengkap}holabos') """

#int untuk angka, float untuk desimal
""" jamBelajar = float(input('belajar berapa jam bos '))
menit = jamBelajar * 60
print (f'anda telah belajar {menit:.0f} menit') """ # :.0 untuk ngilangin desimal di output

#function
def cekNama ():
    nama = input ('siapa namamu?').strip().title() #indentasi harus bener, klik tab sekali
    sapa(nama)

def sapa (to='pelajar ai'):
    print(f'halo {to}! aman bos')

cekNama()



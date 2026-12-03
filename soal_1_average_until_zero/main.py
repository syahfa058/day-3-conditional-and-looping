# Soal 2 - Rata-rata Sampai Angka 0
# Baca instruksi lengkap di README.md pada folder ini.

# TODO: minta bilangan bulat berulang kali sampai user memasukkan 0,
#       lalu cetak rata-ratanya (angka 0 tidak ikut dihitung)

jumlah = 0 
banyak_data = 0
input_user = -1

while input_user != 0:
  input_user = int(input())
  jumlah += input_user
  banyak_data += 1 
if banyak_data > 0:
  rata_rata = jumlah / banyak_data
else:
  print("No Data")
  
print(jumlah)
print(banyak_data)
rata_rata = jumlah / banyak_data
print(rata_rata)
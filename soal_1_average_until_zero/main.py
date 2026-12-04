# Soal 2 - Rata-rata Sampai Angka 0
# Baca instruksi lengkap di README.md pada folder ini.

# TODO: minta bilangan bulat berulang kali sampai user memasukkan 0,
#       lalu cetak rata-ratanya (angka 0 tidak ikut dihitung)

jumlah = 0 
banyak_data = 0
input_user = -1

<<<<<<< HEAD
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
=======
jumlah = 0
banyak_data = 0
input_user = -1

while input_user != 0:
    input_user = int(input())
    if input_user == 0 and banyak_data == 0:
        print("no data")
        break
    jumlah += input_user
    banyak_data += 1
else:
    rata_rata = jumlah / (banyak_data - 1)
    print(f"average = {rata_rata}")
>>>>>>> cc97ef4f2abb177a63a267866d02bf096f812a92

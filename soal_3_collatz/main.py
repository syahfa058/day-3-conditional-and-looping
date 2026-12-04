# Take Home Test - Berapa Langkah Menuju 1?
# Baca instruksi lengkap di README.md.

n = int(input("Masukkan bilangan bulat positif: "))

# TODO: cetak "steps = <jumlah langkah>" dan "peak = <nilai terbesar>"
#       atau cetak "invalid" jika n bukan bilangan positif

#input
cari steps dan peak dari n

#logic
try:
    n = int(input("Masukin bilangan apa bae: "))
    if n <= 0:
        print("invalid")
    else:
        steps = 0
        peak = n
        while n != 1:
            if n % 2 == 0:
                n = n // 2
            else:
                n = n * 3 + 1
            steps += 1
            if n > peak:
                peak = n
        print("steps =", steps)
        print("peak =", peak)
except ValueError:
    print("invalid")

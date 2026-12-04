# Soal 2 - Jumlah Bilangan Prima dalam Sebuah Range

**Konsep:** validasi dengan `if`, `for` + `range()`, nested loop, `break`, `else` pada loop

## Deskripsi

Program meminta dua bilangan bulat: **batas bawah** (`lower`) lalu **batas atas** (`upper`).
Hitung dan cetak **jumlah semua bilangan prima** dari `lower` sampai `upper` (keduanya ikut dihitung).

Range dianggap **tidak valid** jika:

- `lower` lebih besar dari `upper`, atau
- `lower` bernilai negatif.

Jika range tidak valid, cetak `range not valid`.

Bilangan prima adalah bilangan **lebih besar dari 1** yang hanya habis dibagi 1 dan dirinya sendiri.

## Contoh

| `lower` | `upper` | Output | Penjelasan |
| --- | --- | --- | --- |
| `0` | `10` | `17` | prima: 2, 3, 5, 7 |
| `10` | `20` | `60` | prima: 11, 13, 17, 19 |
| `14` | `16` | `0` | tidak ada prima di range ini |
| `10` | `0` | `range not valid` | `lower` lebih besar dari `upper` |
| `-1` | `10` | `range not valid` | `lower` negatif |

## Ketentuan

- Dua baris input sudah disediakan di `main.py`.
- Jangan `import` library apa pun, dan jangan menulis daftar bilangan prima secara manual.
- Kalau range valid tetapi tidak ada bilangan prima, cetak `0`.

## Petunjuk

<details>
<summary>Petunjuk 1 - Pecah masalahnya menjadi tiga langkah</summary>

Bayangkan sebuah saringan. Setiap angka dalam range lewat satu per satu, hanya yang lolos sebagai prima yang dijumlahkan.

| Langkah | Input | Proses | Output |
| --- | --- | --- | --- |
| 1. Validasi range | `lower=10, upper=0` | `lower > upper` bernilai `True` | `range not valid` (program selesai) |
| 1. Validasi range | `lower=-1, upper=10` | `lower < 0` bernilai `True` | `range not valid` (program selesai) |
| 2. Cek satu angka | `7` | coba bagi dengan 2, 3, 4, 5, 6: tidak ada yang habis | `7` prima |
| 2. Cek satu angka | `9` | `9 % 3 == 0`, ketemu pembagi | `9` bukan prima |
| 2. Cek satu angka | `1` atau `0` | angka kurang dari 2 | bukan prima |
| 3. Loop seluruh range | `lower=0, upper=10` | cek 0, 1, 2, ..., 10; yang prima ditambahkan ke `total` | `17` |

</details>

<details>
<summary>Petunjuk 2 - Analogi kue untuk cek prima</summary>

Kamu punya 7 kue dan mau membaginya rata ke 2, 3, 4, 5, atau 6 orang. Tidak ada yang bisa dibagi habis, jadi 7 itu **prima**.
Dengan 9 kue, kamu bisa membaginya rata ke 3 orang, jadi 9 **bukan prima**.

Dalam kode: untuk setiap angka `n`, coba semua pembagi dari 2 sampai `n - 1`.
Begitu ada satu pembagi yang membuat `n % pembagi == 0`, hentikan pencarian dengan `break`.

</details>

<details>
<summary>Petunjuk 3 - Kerangka tanpa jawaban</summary>

Struktur umum yang bisa kamu pakai:

1. `if` range tidak valid: cetak pesan.
2. `else`: siapkan `total = 0`, lalu `for` setiap angka dalam range.
3. Di dalam `for` itu, ada loop kedua untuk mencari pembagi.
4. Kalau tidak ada pembagi yang ketemu (dan angkanya lebih dari 1), tambahkan angka ke `total`.
5. Setelah semua angka dicek, cetak `total`.

Ingat dari materi: `else` pada loop hanya berjalan kalau loop selesai **tanpa** `break`. Ini cocok untuk langkah 4.
Perhatikan juga bahwa `range(a, b)` berhenti **sebelum** `b`. Bagaimana caranya agar `upper` ikut dicek?

</details>

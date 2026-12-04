# Take Home Test - Collatz: Berapa Langkah Menuju 1?

**Konsep:** `while`, `if-else`, variabel penghitung, melacak nilai terbesar, validasi input



## Deskripsi

Program meminta satu bilangan bulat `n`. Selama `n` belum sama dengan `1`, lakukan aturan berikut pada `n`:

- jika `n` **genap**, ganti `n` dengan `n` dibagi 2
- jika `n` **ganjil**, ganti `n` dengan `n` dikali 3, lalu ditambah 1

Setiap kali aturan dijalankan dihitung sebagai **satu langkah**. Cetak dua hal:

- `steps`: berapa banyak langkah sampai `n` menjadi `1`
- `peak`: nilai **terbesar** yang pernah dimiliki `n` selama proses, termasuk nilai awalnya

Jika input **bukan bilangan positif** (0 atau negatif), cetak `invalid`.

Format output:

```
steps = <jumlah langkah>
peak = <nilai terbesar>
```

## Contoh

Contoh `n = 6`: 6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1

| Input | Output |
| --- | --- |
| `6` | `steps = 8` dan `peak = 16` |
| `7` | `steps = 16` dan `peak = 52` |
| `2` | `steps = 1` dan `peak = 2` |
| `1` | `steps = 0` dan `peak = 1` |
| `0` | `invalid` |
| `-5` | `invalid` |

## Ketentuan

- Gunakan loop `while`.
- Jangan `import` library apa pun.
- Kamu tidak perlu menyimpan semua angka dalam urutan. Cukup lacak nilai yang dibutuhkan.
- Output `invalid` hanya berisi kata itu saja, tanpa `steps` atau `peak`.

## Petunjuk

<details>
<summary>Petunjuk 1 - Pecah menjadi tiga tahap</summary>

| Tahap | Input | Proses | Output |
| --- | --- | --- | --- |
| 1. Validasi | `n = 0` | `0` bukan bilangan positif, loop tidak boleh dijalankan | `invalid` |
| 2. Loop | `n = 6` | ulangi aturan genap/ganjil sampai `n == 1`, sambil mencatat `steps` dan `peak` | (belum ada) |
| 3. Cetak | `steps = 8`, `peak = 16` | loop sudah berhenti | `steps = 8` dan `peak = 16` |

Pikirkan: kenapa validasi harus dilakukan **sebelum** loop? Apa yang terjadi pada loop jika `n = 0`?

</details>

<details>
<summary>Petunjuk 2 - Jejak program untuk n = 6</summary>

Analogi: seorang pendaki mencatat **titik tertinggi** yang pernah ia injak. Meskipun akhirnya ia turun, catatan titik tertingginya tetap.
Variabel `peak` bekerja seperti catatan itu.

| Putaran | `n` sebelum | Genap atau ganjil? | `n` sesudah | `steps` | `peak` |
| --- | --- | --- | --- | --- | --- |
| Awal | - | - | 6 | 0 | 6 |
| 1 | 6 | genap | 3 | 1 | 6 |
| 2 | 3 | ganjil | 10 | 2 | 10 |
| 3 | 10 | genap | 5 | 3 | 10 |
| 4 | 5 | ganjil | 16 | 4 | 16 |
| 5 | 16 | genap | 8 | 5 | 16 |
| 6 | 8 | genap | 4 | 6 | 16 |
| 7 | 4 | genap | 2 | 7 | 16 |
| 8 | 2 | genap | 1 | 8 | 16 |

Setelah putaran 8, `n` sudah `1` sehingga loop berhenti.

Pertanyaan untuk dipikirkan:

- Berapa nilai awal `peak` yang tepat? Coba pikirkan kasus `n = 1` dan `n = 2`.
- Kapan `peak` harus diperbarui: sebelum atau sesudah `n` berubah?
- Pembagian dengan `/` menghasilkan angka desimal (`6 / 2` adalah `3.0`). Ada operator pembagian lain yang menghasilkan bilangan bulat, yaitu `//` (`6 // 2` adalah `3`).

</details>

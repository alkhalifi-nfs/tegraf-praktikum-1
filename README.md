# Tugas Praktikum 1 - Teori Graf

Program untuk mencari **Largest Monotonically Increasing Subsequence** dari sebuah deret bilangan
menggunakan **tree** (materi TG 02 Tree, halaman 3).

## Cara kerja

1. Buat sebuah **root** kosong. Anak dari root adalah setiap angka pada deret.
2. Anak dari sebuah node adalah angka-angka **sesudahnya** yang **lebih besar** dari node tersebut.
   Langkah ini diulang secara rekursif sampai tidak ada lagi angka yang bisa ditambahkan.
3. Setiap jalur dari root ke daun adalah sebuah subsequence yang naik.
   Dengan **DFS**, dicari jalur **terpanjang**. Jalur itulah jawabannya.

Contoh deret dari slide: `4, 1, 13, 7, 0, 2, 8, 11, 3`

```
Panjang subsequence terpanjang: 4
1. [4, 7, 8, 11]
2. [1, 7, 8, 11]
3. [1, 2, 8, 11]
4. [0, 2, 8, 11]
```

## Cara menjalankan

```
python lis_tree.py
```

Fitur:
- Masukkan deret sendiri, dipisah spasi atau koma (bilangan negatif juga bisa).
- Tekan Enter tanpa input untuk memakai contoh dari slide.
- Input yang salah tidak membuat program error, cukup diminta ulang.
- Pilihan untuk menampilkan tree yang terbentuk.
- Menampilkan **semua** subsequence terpanjang, bukan hanya satu.
- Bisa mencoba deret lain tanpa menjalankan ulang program.

## Catatan

Tree memuat semua kemungkinan subsequence yang naik, sehingga ukurannya bertambah sangat cepat
(eksponensial) jika deretnya panjang. Untuk deret pendek seperti contoh di slide, program berjalan seketika.

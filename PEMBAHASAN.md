# Pembahasan Tugas Praktikum 1

## 1. Soal

Implementasikan program untuk menyelesaikan permasalahan **Largest Monotonically Increasing Subsequence**
(materi TG 02 Tree, halaman 3), dengan contoh deret:

```
4, 1, 13, 7, 0, 2, 8, 11, 3
```

## 2. Pengertian

- **Subsequence** adalah deret yang diambil dari deret asal dengan membuang nol atau lebih elemen,
  **tanpa mengubah urutan**. Contoh: `1, 7, 11` adalah subsequence dari deret di atas.
- **Monotonically increasing** berarti setiap elemen **lebih besar** dari elemen sebelumnya.
- **Largest monotonically increasing subsequence (LIS)** adalah subsequence naik yang **paling panjang**.

## 3. Ide: menggunakan tree

Semua subsequence yang naik dapat disusun menjadi sebuah **tree**:

1. Buat sebuah **root** (kosong). Anak dari root adalah **setiap angka** pada deret.
2. Anak dari sebuah node bernilai `x` (pada posisi `i`) adalah setiap angka **sesudah posisi `i`**
   yang **lebih besar dari `x`**.
3. Ulangi langkah 2 untuk setiap node baru sampai tidak ada lagi angka yang bisa ditambahkan.
   Node yang tidak punya anak disebut **daun**.

Karena tree tidak memiliki cycle dan setiap pasang vertex dihubungkan oleh **tepat satu path**
(Teorema 2-1), setiap path dari root ke sebuah node menggambarkan **tepat satu** subsequence yang naik.
Jadi, mencari LIS sama dengan **mencari path terpanjang dari root ke daun**.

### Contoh membangun tree (sebagian)

| Node | Angka sesudahnya | Yang lebih besar (anak) |
|------|------------------|-------------------------|
| 4    | 1, 13, 7, 0, 2, 8, 11, 3 | 13, 7, 8, 11 |
| 4 → 13 | 7, 0, 2, 8, 11, 3 | (tidak ada, daun) |
| 4 → 7 | 0, 2, 8, 11, 3 | 8, 11 |
| 4 → 7 → 8 | 11, 3 | 11 |
| 4 → 7 → 8 → 11 | 3 | (tidak ada, daun) |

Path `root → 4 → 7 → 8 → 11` memiliki 4 node angka, jadi `4, 7, 8, 11` adalah subsequence naik dengan panjang 4.
Cara yang sama dilakukan untuk anak root yang lain (1, 13, 7, 0, 2, 8, 11, 3).
Tree lengkapnya memiliki **48 node** (tanpa root) dan **29 daun**, sama seperti gambar pada slide.

![Tree hasil program](screenshot_gui.png)

## 4. Mencari path terpanjang dengan DFS

Tree ditelusuri secara **DFS (Depth First Search)** dari root:

- Jika node adalah **daun**, path terpanjangnya hanya node itu sendiri.
- Jika tidak, cari path terpanjang dari setiap anak, ambil yang **paling panjang**,
  lalu tambahkan node saat ini di depannya.
- Jika ada beberapa path yang sama panjang, **semuanya disimpan**, sehingga program menampilkan semua jawaban.

## 5. Hasil untuk contoh soal

Panjang LIS = **4**, dengan 4 kemungkinan jawaban:

1. `4, 7, 8, 11`
2. `1, 7, 8, 11`
3. `1, 2, 8, 11`
4. `0, 2, 8, 11`

## 6. Kompleksitas dan kelemahan

- Setiap node pada tree mewakili **satu** subsequence naik. Jumlah node = jumlah subsequence naik pada deret.
- Kasus terburuk adalah deret yang sudah urut naik, misalnya `0, 1, 2, ..., n-1`.
  Semua subsequence-nya naik, sehingga jumlah node menjadi **2ⁿ − 1** (eksponensial).
  Contoh: 10 angka menghasilkan 1023 node, 20 angka menghasilkan sekitar 1 juta node.
- Oleh karena itu metode tree cocok untuk deret pendek dan untuk **memvisualisasikan** semua kemungkinan.
  Untuk deret yang sangat panjang, ada metode lain seperti dynamic programming (O(n²)).

## 7. Fitur program

- **`lis_tree.py`** (terminal): input deret sendiri (spasi/koma, bilangan negatif bisa),
  Enter untuk contoh slide, validasi input, pilihan menampilkan tree, semua jawaban ditampilkan,
  dan bisa mencoba deret lain tanpa menjalankan ulang.
- **`lis_gui.py`** (GUI): menggambar tree bertingkat seperti slide, jalur LIS diwarnai,
  klik salah satu jawaban untuk menyorot jalurnya saja, ada scroll untuk tree yang lebar.
  Tree dengan lebih dari 300 node tidak digambar, dan input dibatasi maksimal 20 angka.
- **`test_lis_tree.py`**: pengujian otomatis untuk contoh soal dan kasus khusus
  (angka kembar, deret turun, satu angka, input salah).

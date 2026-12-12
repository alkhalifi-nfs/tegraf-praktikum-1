# Tugas Praktikum 1 - Teori Graf

Program untuk mencari **Largest Monotonically Increasing Subsequence** dari sebuah deret bilangan
menggunakan **tree** (materi TG 02 Tree, halaman 3).

![Tampilan GUI](screenshot_gui.png)

## Isi repository

| File | Keterangan |
|------|------------|
| `lis_tree.py` | Algoritma tree + program terminal |
| `lis_gui.py` | Program GUI (tkinter) untuk menggambar tree dan menyorot jalur LIS |
| `test_lis_tree.py` | Pengujian otomatis |
| `contoh_output.txt` | Contoh hasil menjalankan program terminal |
| `PEMBAHASAN.md` | Pembahasan soal, cara kerja, kompleksitas, dan kelemahan |

## Cara kerja singkat

1. Buat sebuah **root** kosong. Anak dari root adalah setiap angka pada deret.
2. Anak dari sebuah node adalah angka-angka **sesudahnya** yang **lebih besar** dari node tersebut (rekursif).
3. Setiap jalur root → daun adalah subsequence yang naik. Dengan **DFS** dicari jalur **terpanjang**.

Contoh deret dari slide `4, 1, 13, 7, 0, 2, 8, 11, 3` menghasilkan panjang **4**:
`[4, 7, 8, 11]`, `[1, 7, 8, 11]`, `[1, 2, 8, 11]`, `[0, 2, 8, 11]`.

Penjelasan lengkap ada di [PEMBAHASAN.md](PEMBAHASAN.md).

## Cara menjalankan

Hanya butuh Python 3 (tkinter sudah termasuk di Python untuk Windows).

Program GUI:
```
python lis_gui.py
```
Ketik deret lalu tekan **Proses** (atau Enter), atau tekan **Contoh** untuk deret dari slide.
Klik salah satu jawaban di bawah untuk menyorot jalurnya saja.

![Menyorot satu jawaban](screenshot_gui_pilih.png)

Program terminal:
```
python lis_tree.py
```

Pengujian:
```
python test_lis_tree.py
```

## Catatan

Tree memuat semua kemungkinan subsequence yang naik, sehingga ukurannya bertambah sangat cepat
(eksponensial) jika deretnya panjang. Karena itu GUI hanya menggambar tree sampai 300 node
dan menerima maksimal 20 angka.

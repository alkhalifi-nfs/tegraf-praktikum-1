# Tugas Praktikum 1 - Teori Graf
# Visualisasi tree untuk Largest Monotonically Increasing Subsequence (tkinter)

import tkinter as tk
from tkinter import messagebox

from lis_tree import CONTOH, Node, bangun_tree, jalur_terpanjang, baca_deret

BATAS_NODE = 300    # tree lebih besar dari ini tidak digambar
BATAS_ANGKA = 20    # supaya tree tidak terlalu besar untuk dibangun
WARNA = "#e67e22"   # warna jalur LIS
R = 16              # jari-jari lingkaran node


def hitung_node(node):
    return 1 + sum(hitung_node(a) for a in node.anak)


def hitung_posisi(root, jarak_x=38, jarak_y=70):
    # daun diletakkan berurutan dari kiri, induk berada di tengah anak-anaknya
    posisi = {}
    daun = [0]

    def atur(node, kedalaman):
        if not node.anak:
            daun[0] += 1
            x = daun[0] * jarak_x
        else:
            for a in node.anak:
                atur(a, kedalaman + 1)
            x = sum(posisi[a][0] for a in node.anak) / len(node.anak)
        posisi[node] = (x, (kedalaman + 1) * jarak_y)

    atur(root, 0)
    return posisi


def cari_node(node, jalur):
    # semua node di tree yang membentuk jalur dengan nilai sesuai `jalur`
    hasil = []
    for a in node.anak:
        if a.nilai == jalur[0]:
            if len(jalur) == 1:
                hasil.append(a)
            else:
                sisa = cari_node(a, jalur[1:])
                if sisa:
                    hasil += [a] + sisa
    return hasil


class AplikasiLIS:
    def __init__(self, jendela):
        jendela.title("Largest Monotonically Increasing Subsequence - Tree")
        jendela.geometry("1200x680")
        self.root = None
        self.hasil = []

        atas = tk.Frame(jendela)
        atas.pack(fill="x", padx=8, pady=8)
        tk.Label(atas, text="Deret:").pack(side="left")
        self.entri = tk.Entry(atas, width=60)
        self.entri.pack(side="left", padx=5)
        self.entri.bind("<Return>", lambda e: self.proses())
        tk.Button(atas, text="Proses", width=10, command=self.proses).pack(side="left", padx=3)
        tk.Button(atas, text="Contoh", width=10, command=self.contoh).pack(side="left", padx=3)

        tengah = tk.Frame(jendela)
        tengah.pack(fill="both", expand=True, padx=8)
        self.kanvas = tk.Canvas(tengah, bg="white")
        geser_x = tk.Scrollbar(tengah, orient="horizontal", command=self.kanvas.xview)
        geser_y = tk.Scrollbar(tengah, orient="vertical", command=self.kanvas.yview)
        self.kanvas.config(xscrollcommand=geser_x.set, yscrollcommand=geser_y.set)
        self.kanvas.grid(row=0, column=0, sticky="nsew")
        geser_y.grid(row=0, column=1, sticky="ns")
        geser_x.grid(row=1, column=0, sticky="ew")
        tengah.rowconfigure(0, weight=1)
        tengah.columnconfigure(0, weight=1)

        bawah = tk.Frame(jendela)
        bawah.pack(fill="x", padx=8, pady=8)
        self.label = tk.Label(bawah, text="Masukkan deret lalu tekan Proses.", anchor="w")
        self.label.pack(fill="x")
        self.daftar = tk.Listbox(bawah, height=5)
        self.daftar.pack(fill="x")
        self.daftar.bind("<<ListboxSelect>>", self.pilih)

    def contoh(self):
        self.entri.delete(0, "end")
        self.entri.insert(0, ", ".join(str(x) for x in CONTOH))
        self.proses()

    def proses(self):
        try:
            deret = baca_deret(self.entri.get())
        except ValueError:
            messagebox.showerror("Input salah", "Masukkan bilangan bulat, dipisah spasi atau koma.")
            return
        if len(deret) > BATAS_ANGKA:
            messagebox.showerror("Terlalu panjang", f"Maksimal {BATAS_ANGKA} angka.")
            return

        self.root = Node()
        bangun_tree(self.root, deret, 0)
        self.hasil = jalur_terpanjang(self.root)

        self.label.config(text=f"Panjang LIS: {len(self.hasil[0])}    |    "
                               f"Jumlah node: {hitung_node(self.root) - 1}    |    "
                               f"Klik jawaban untuk menyorot jalurnya")
        self.daftar.delete(0, "end")
        self.daftar.insert("end", "Semua jawaban")
        for i, jalur in enumerate(self.hasil, 1):
            self.daftar.insert("end", f"{i}. {jalur}")
        self.gambar(self.semua_sorot())

    def semua_sorot(self):
        sorot = set()
        for jalur in self.hasil:
            sorot.update(cari_node(self.root, jalur))
        return sorot

    def pilih(self, event):
        pilihan = self.daftar.curselection()
        if not pilihan or self.root is None:
            return
        i = pilihan[0]
        if i == 0:
            self.gambar(self.semua_sorot())
        else:
            self.gambar(set(cari_node(self.root, self.hasil[i - 1])))

    def gambar(self, sorot):
        k = self.kanvas
        k.delete("all")
        if hitung_node(self.root) - 1 > BATAS_NODE:
            k.create_text(20, 30, anchor="w", font=("Arial", 12),
                          text=f"Tree terlalu besar untuk digambar (lebih dari {BATAS_NODE} node).")
            k.config(scrollregion=(0, 0, 600, 100))
            return

        posisi = hitung_posisi(self.root)

        # garis dulu supaya berada di belakang node
        for node, (x, y) in posisi.items():
            for a in node.anak:
                ax, ay = posisi[a]
                if a in sorot:
                    k.create_line(x, y, ax, ay, fill=WARNA, width=3)
                else:
                    k.create_line(x, y, ax, ay, fill="#cccccc")

        for node, (x, y) in posisi.items():
            if node is self.root:
                k.create_oval(x - R, y - R, x + R, y + R, fill="black")
                k.create_text(x, y, text="root", fill="white", font=("Arial", 7))
                continue
            isi = WARNA if node in sorot else "white"
            k.create_oval(x - R, y - R, x + R, y + R, fill=isi, outline="#555555")
            k.create_text(x, y, text=str(node.nilai), font=("Arial", 10, "bold"))

        x1, y1, x2, y2 = k.bbox("all")
        k.config(scrollregion=(x1 - 20, y1 - 20, x2 + 20, y2 + 20))


if __name__ == "__main__":
    jendela = tk.Tk()
    AplikasiLIS(jendela)
    jendela.mainloop()

# Tugas Praktikum 1 - Teori Graf
# Largest Monotonically Increasing Subsequence menggunakan tree

CONTOH = [4, 1, 13, 7, 0, 2, 8, 11, 3]


class Node:
    def __init__(self, nilai=None):
        self.nilai = nilai
        self.anak = []


def bangun_tree(node, deret, mulai):
    # anak dari node = angka sesudahnya yang lebih besar
    for i in range(mulai, len(deret)):
        if node.nilai is None or deret[i] > node.nilai:
            baru = Node(deret[i])
            bangun_tree(baru, deret, i + 1)
            node.anak.append(baru)


def jalur_terpanjang(node):
    # DFS: cari semua jalur terpanjang dari node ke daun
    if not node.anak:
        return [[node.nilai]]

    terpanjang = []
    for a in node.anak:
        for jalur in jalur_terpanjang(a):
            if not terpanjang or len(jalur) > len(terpanjang[0]):
                terpanjang = [jalur]
            elif len(jalur) == len(terpanjang[0]) and jalur not in terpanjang:
                terpanjang.append(jalur)

    if node.nilai is None:
        return terpanjang
    return [[node.nilai] + jalur for jalur in terpanjang]


def cetak_tree(node, kedalaman=0):
    if node.nilai is None:
        print("(root)")
    else:
        print("    " * kedalaman + str(node.nilai))
    for a in node.anak:
        cetak_tree(a, kedalaman + 1)


def baca_deret(teks):
    deret = [int(x) for x in teks.replace(",", " ").split()]
    if not deret:
        raise ValueError("deret kosong")
    return deret


def main():
    print("=== Largest Monotonically Increasing Subsequence (Tree) ===")
    while True:
        teks = input("\nMasukkan deret (pisah spasi/koma, Enter = contoh slide): ")
        if teks.strip() == "":
            deret = CONTOH
        else:
            try:
                deret = baca_deret(teks)
            except ValueError:
                print("Input salah, masukkan bilangan bulat saja.")
                continue

        print("Deret:", deret)
        root = Node()
        bangun_tree(root, deret, 0)

        if input("Tampilkan tree? (y/n): ").lower() == "y":
            cetak_tree(root)

        hasil = jalur_terpanjang(root)
        print("\nPanjang subsequence terpanjang:", len(hasil[0]))
        for i, jalur in enumerate(hasil, 1):
            print(f"{i}. {jalur}")

        if input("\nCoba deret lain? (y/n): ").lower() != "y":
            break


if __name__ == "__main__":
    main()

from lis_tree import Node, bangun_tree, jalur_terpanjang, baca_deret, CONTOH
from lis_gui import hitung_node, hitung_posisi, cari_node


def lis(d):
    r = Node()
    bangun_tree(r, d, 0)
    return jalur_terpanjang(r)


def test_contoh_slide():
    hasil = lis([4, 1, 13, 7, 0, 2, 8, 11, 3])
    assert sorted(hasil) == sorted([[4, 7, 8, 11], [1, 7, 8, 11], [1, 2, 8, 11], [0, 2, 8, 11]])

def test_kembar(): assert lis([1, 2, 2, 3]) == [[1, 2, 3]]
def test_turun(): assert lis([5, 4, 3]) == [[5], [4], [3]]
def test_satu(): assert lis([7]) == [[7]]

def test_tree_slide_anak_root():
    r = Node()
    bangun_tree(r, [4, 1, 13, 7, 0, 2, 8, 11, 3], 0)
    assert [a.nilai for a in r.anak] == [4, 1, 13, 7, 0, 2, 8, 11, 3]
    assert [a.nilai for a in r.anak[0].anak] == [13, 7, 8, 11]
    assert [a.nilai for a in r.anak[1].anak] == [13, 7, 2, 8, 11, 3]

def test_baca(): assert baca_deret("-3, 5 -1,2") == [-3, 5, -1, 2]

def test_baca_salah():
    for t in ["1 a 3", ", ,", ""]:
        try:
            baca_deret(t)
            assert False, t
        except ValueError:
            pass


# tes untuk fungsi bantu GUI
def test_hitung_node():
    r = Node()
    bangun_tree(r, CONTOH, 0)
    assert hitung_node(r) == 49

def test_posisi_satu():
    r = Node()
    bangun_tree(r, [7], 0)
    p = hitung_posisi(r)
    assert p[r][0] == p[r.anak[0]][0]

def test_posisi_induk_tengah():
    r = Node()
    bangun_tree(r, [1, 2, 3], 0)
    p = hitung_posisi(r)
    xs = [p[a][0] for a in r.anak]
    assert p[r][0] == sum(xs) / len(xs)

def test_cari_node_slide():
    r = Node()
    bangun_tree(r, CONTOH, 0)
    assert [n.nilai for n in cari_node(r, [4, 7, 8, 11])] == [4, 7, 8, 11]

def test_cari_node_kembar():
    r = Node()
    bangun_tree(r, [1, 2, 2, 3], 0)
    assert len(cari_node(r, [1, 2, 3])) == 5


for nama, f in list(globals().items()):
    if nama.startswith("test_"):
        f(); print("PASS", nama)

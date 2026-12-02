
# UTS MATRIKS DAN VEKTOR
# Nama  : Tresno Anggara Saputra
# NIM   : 2510614036
# Kelas : 25A1

import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

np.set_printoptions(precision=2, suppress=True)

print("=" * 55)
print("       PROGRAM UTS MATRIKS DAN VEKTOR")
print("=" * 55)


# =====================================================
# SOAL 1 - STUDI KASUS UMKM
# =====================================================

print("\n========== SOAL 1: UMKM ==========")

A = np.array([
    [120, 80, 60],
    [90, 110, 40],
    [70, 60, 100]
])

B = np.array([
    [100, 95, 70],
    [85, 120, 55],
    [90, 50, 110]
])

p = np.array([[25], [18], [15]])
c = np.array([[17], [12], [10]])

S = A + B
D = B - A
pendapatan = S @ p
keuntungan = S @ (p - c)
transpose_S = S.T

print("Matriks A:\n", A)
print("\nMatriks B:\n", B)
print("\nHasil A + B:\n", S)
print("\nHasil B - A:\n", D)
print("\nPendapatan UMKM (ribuan rupiah):\n", pendapatan)
print("\nKeuntungan UMKM (ribuan rupiah):\n", keuntungan)
print("\nTranspose matriks S:\n", transpose_S)


# =====================================================
# SOAL 2 - NILAI MAHASISWA
# =====================================================

print("\n========== SOAL 2: NILAI MAHASISWA ==========")

N = np.array([
    [80, 70, 75],
    [65, 60, 58],
    [90, 85, 88],
    [70, 55, 62]
])

w = np.array([[0.25], [0.35], [0.40]])

R = np.array([
    [0, 0, 0],
    [0, 10, 0],
    [0, 0, 0],
    [0, 8, 0]
])

nilai_awal = N @ w
N_baru = N + R
nilai_remedial = N_baru @ w
transpose_N = N.T
rata_rata = np.mean(N, axis=0)

w_baru = np.array([[0.30], [0.30], [0.40]])
nilai_bobot_baru = N @ w_baru

print("Matriks nilai N:\n", N)
print("\nNilai akhir awal:\n", nilai_awal)
print("\nMatriks setelah remedial:\n", N_baru)
print("\nNilai setelah remedial:\n", nilai_remedial)
print("\nTranspose N:\n", transpose_N)
print("\nRata-rata setiap komponen:\n", rata_rata)
print("\nNilai dengan bobot baru:\n", nilai_bobot_baru)


# =====================================================
# SOAL 3 - PRODUKSI KUE
# =====================================================

print("\n========== SOAL 3: PRODUKSI KUE ==========")

Q = np.array([
    [20, 15, 10],
    [25, 10, 20]
])

M = np.array([
    [0.5, 0.4, 8, 0.2],
    [0.4, 0.5, 6, 0.3],
    [0.6, 0.3, 2, 0.4]
])

harga = np.array([[12], [15], [2], [40]])

# Perkalian M x Q tidak valid karena ordonya tidak sesuai.
print("Ordo M:", M.shape)
print("Ordo Q:", Q.shape)
print("M x Q tidak dapat dilakukan karena dimensinya tidak cocok.")

# Perkalian Q x M
kebutuhan = Q @ M

# Menghitung biaya produksi
biaya_produksi = kebutuhan @ harga

# Menghitung biaya bahan baku setiap produk
biaya_per_produk = M @ harga

# Transpose
transpose_kebutuhan = kebutuhan.T

print("\nMatriks kebutuhan bahan baku:\n", kebutuhan)
print("\nBiaya produksi (ribuan rupiah):\n", biaya_produksi)
print("\nBiaya bahan baku per produk (ribuan rupiah):\n",
      biaya_per_produk)
print("\nTranspose matriks kebutuhan:\n", transpose_kebutuhan)


# =====================================================
# SOAL 4 - GRAF BERARAH RUTE BUS
# =====================================================

print("\n========== SOAL 4: GRAF BERARAH ==========")

kota = ["Tasikmalaya", "Ciamis", "Garut", "Banjar"]

A_bus = np.array([
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 1, 0, 0],
    [0, 1, 0, 0]
])

transpose_bus = A_bus.T
A_pangkat_2 = A_bus @ A_bus
jalur_dua = A_bus + A_pangkat_2

print("Matriks ketetanggaan:\n", A_bus)
print("\nTranspose matriks:\n", transpose_bus)
print("\nMatriks A pangkat 2:\n", A_pangkat_2)
print("\nJalur maksimal dua perjalanan:\n", jalur_dua)

print("\nDerajat keluar:")
for i in range(4):
    print(kota[i], "=", np.sum(A_bus[i, :]))

print("\nDerajat masuk:")
for i in range(4):
    print(kota[i], "=", np.sum(A_bus[:, i]))

# Menambahkan rute Banjar menuju Garut
A_baru = A_bus.copy()
A_baru[3, 2] = 1

jalur_baru = A_baru + (A_baru @ A_baru)

print("\nMatriks setelah penambahan rute Banjar ke Garut:\n",
      A_baru)
print("\nJalur maksimal dua perjalanan setelah penambahan rute:\n",
      jalur_baru)

# Menggambar graf berarah
G = nx.DiGraph()
G.add_nodes_from(["T", "C", "G", "B"])

daftar_rute = [
    ("T", "C"),
    ("T", "G"),
    ("C", "T"),
    ("C", "B"),
    ("G", "T"),
    ("G", "C"),
    ("B", "C")
]

G.add_edges_from(daftar_rute)

pos = {
    "T": (0, 1),
    "C": (2, 1),
    "G": (0, -1),
    "B": (2, -1)
}

plt.figure(figsize=(7, 5))
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2200,
    node_color="lightblue",
    font_size=12,
    font_weight="bold",
    arrows=True,
    arrowsize=20
)

plt.title("Graf Berarah Rute Bus Antar Kota")
plt.axis("off")
plt.tight_layout()
plt.savefig("graf_soal4.png", dpi=200)
plt.show()


# =====================================================
# SOAL 5 - TRANSFORMASI GEOMETRI
# =====================================================

print("\n========== SOAL 5: TRANSFORMASI GEOMETRI ==========")

P = np.array([
    [1, 4, 2],
    [1, 1, 3]
])

S = np.array([
    [2, 0],
    [0, 1]
])

R_rotasi = np.array([
    [0, -1],
    [1, 0]
])

T = np.array([
    [3, 3, 3],
    [-1, -1, -1]
])

# Skala kemudian rotasi
SP = S @ P
P1 = R_rotasi @ SP

# Rotasi kemudian skala
RP = R_rotasi @ P
P2 = S @ RP

# Membandingkan urutan perkalian
RS = R_rotasi @ S
SR = S @ R_rotasi

# Translasi
hasil_translasi = P1 + T

# Transpose
transpose_P = P.T

print("Matriks P:\n", P)
print("\nHasil S x P:\n", SP)
print("\nHasil P1 = R x (S x P):\n", P1)
print("\nHasil R x P:\n", RP)
print("\nHasil P2 = S x (R x P):\n", P2)
print("\nHasil R x S:\n", RS)
print("\nHasil S x R:\n", SR)
print("\nHasil translasi P1 + T:\n", hasil_translasi)
print("\nTranspose P:\n", transpose_P)

# Menggambar segitiga awal, P1, dan P2
segitiga_awal = P.T
segitiga_P1 = P1.T
segitiga_P2 = P2.T

plt.figure(figsize=(9, 7))

# Menutup bentuk segitiga dengan mengulang titik pertama
def gambar_segitiga(titik, label, marker):
    titik_tutup = np.vstack([titik, titik[0]])
    plt.plot(
        titik_tutup[:, 0],
        titik_tutup[:, 1],
        marker=marker,
        label=label
    )

gambar_segitiga(segitiga_awal, "Segitiga Awal (P)", "o")
gambar_segitiga(segitiga_P1, "Hasil Transformasi P1", "s")
gambar_segitiga(segitiga_P2, "Hasil Transformasi P2", "^")

plt.axhline(0, linewidth=1)
plt.axvline(0, linewidth=1)
plt.grid(True)
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y")
plt.title("Grafik Transformasi Geometri")
plt.legend()
plt.axis("equal")
plt.tight_layout()
plt.savefig("graf_soal5.png", dpi=200)
plt.show()


# =====================================================
# PROGRAM SELESAI
# =====================================================

print("\n" + "=" * 55)
print("SEMUA PERHITUNGAN SOAL 1 SAMPAI 5 SELESAI")
print("=" * 55)

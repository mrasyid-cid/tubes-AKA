import time
import matplotlib.pyplot as plt
import sys
import gc
gc.disable()
sys.setrecursionlimit(20000)

n = 50
def segitiga_rekursif(n, i=1):
    if i > n:
        return

    cetak = " " * (n - i) + "*" * (2 * i - 1)
    print(cetak)
    segitiga_rekursif(n, i + 1)

def segitiga_iteratif(n):
    for i in range(1, n + 1):
        cetak = " " * (n - i) + "*" * (2 * i - 1)
        print(cetak)

def hitung_waktu_rekursif(n):
    start = time.perf_counter()
    segitiga_rekursif(n)
    end = time.perf_counter()
    return end - start

def hitung_waktu_iteratif(n):
    start = time.perf_counter()
    segitiga_iteratif(n)
    end = time.perf_counter()
    return end - start

# Contoh pemanggilan
waktu_rekursif = hitung_waktu_rekursif(n)
waktu_iteratif = hitung_waktu_iteratif(n)
print(f"Running time rekursif: {waktu_rekursif:.8f} detik")
print(f"Running time iteratif: {waktu_iteratif:.8f} detik")

def print_hasil(n):
    print("Hasil segitiga dengan n =", n)
    for i in range(1, n + 1):
        spasi = n - i
        bintang = 2 * i - 1
        print(" " * spasi + "*" * bintang)

print_hasil(n)

def ukur_waktu(func, n, repeat=100):
    total = 0
    for _ in range(repeat):
        start = time.perf_counter()
        func(n)
        end = time.perf_counter()
        total += end - start
    return total / repeat

n_values = [1, 10, 20, 50, 100, 250, 500, 750, 1000, 2000, 5000, 10000]

waktu_rekursif = []
waktu_iteratif = []

for n in n_values:
    waktu_rekursif.append(ukur_waktu(segitiga_rekursif, n))
    waktu_iteratif.append(ukur_waktu(segitiga_iteratif, n))


plt.figure()
plt.plot(n_values, waktu_rekursif, marker='o', label='Rekursif')
plt.plot(n_values, waktu_iteratif, marker='o', label='Iteratif')
plt.xlabel("Ukuran Input (n)")
plt.ylabel("Running Time (detik)")
plt.title("Perbandingan Running Time Rekursif vs Iteratif Algoritma Segitiga Bintang")
plt.legend()
plt.show()

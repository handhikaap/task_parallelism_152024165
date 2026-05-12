"""
Task Parallelism - NRP: 152024165
Nama: Handhika Adhitya Pranata

Task Parallelism: Menjalankan TUGAS BERBEDA secara bersamaan (concurrent)
menggunakan Python threading dan multiprocessing.
"""

import threading
import multiprocessing
import time
import math
import random

# ─────────────────────────────────────────────
# TASK DEFINITIONS - Setiap fungsi = tugas berbeda
# ─────────────────────────────────────────────

def task_hitung_prima(batas, hasil, lock):
    """Task 1: Menghitung bilangan prima hingga batas tertentu."""
    nama = "Task-1 [Hitung Prima]"
    print(f"[{time.strftime('%H:%M:%S')}] {nama} MULAI berjalan di thread: {threading.current_thread().name}")
    prima = []
    for n in range(2, batas):
        is_prime = all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1))
        if is_prime:
            prima.append(n)
    with lock:
        hasil['prima'] = prima
    print(f"[{time.strftime('%H:%M:%S')}] {nama} SELESAI → Ditemukan {len(prima)} bilangan prima (hingga {batas})")


def task_sorting_data(data, hasil, lock):
    """Task 2: Mengurutkan data acak menggunakan bubble sort."""
    nama = "Task-2 [Sorting Data]"
    print(f"[{time.strftime('%H:%M:%S')}] {nama} MULAI berjalan di thread: {threading.current_thread().name}")
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    with lock:
        hasil['sorted'] = arr
    print(f"[{time.strftime('%H:%M:%S')}] {nama} SELESAI → {len(arr)} elemen terurut: {arr[:5]}...{arr[-5:]}")


def task_hitung_faktorial(angka, hasil, lock):
    """Task 3: Menghitung faktorial dari angka besar."""
    nama = "Task-3 [Hitung Faktorial]"
    print(f"[{time.strftime('%H:%M:%S')}] {nama} MULAI berjalan di thread: {threading.current_thread().name}")
    time.sleep(0.1)  # Simulasi komputasi
    hasil_faktorial = math.factorial(angka)
    with lock:
        hasil['faktorial'] = hasil_faktorial
    digit = len(str(hasil_faktorial))
    print(f"[{time.strftime('%H:%M:%S')}] {nama} SELESAI → {angka}! memiliki {digit} digit")


def task_statistik(data, hasil, lock):
    """Task 4: Menghitung statistik deskriptif dari dataset."""
    nama = "Task-4 [Statistik Data]"
    print(f"[{time.strftime('%H:%M:%S')}] {nama} MULAI berjalan di thread: {threading.current_thread().name}")
    time.sleep(0.05)
    mean = sum(data) / len(data)
    variance = sum((x - mean) ** 2 for x in data) / len(data)
    std_dev = math.sqrt(variance)
    sorted_data = sorted(data)
    median = sorted_data[len(sorted_data) // 2]
    with lock:
        hasil['statistik'] = {
            'mean': round(mean, 4),
            'std_dev': round(std_dev, 4),
            'median': median,
            'min': min(data),
            'max': max(data)
        }
    print(f"[{time.strftime('%H:%M:%S')}] {nama} SELESAI → Mean={mean:.2f}, StdDev={std_dev:.2f}, Median={median}")


# ─────────────────────────────────────────────
# MAIN: Eksekusi SEQUENTIAL vs PARALLEL
# ─────────────────────────────────────────────

def jalankan_sequential(batas_prima, data_sort, angka_faktorial, data_statistik):
    """Menjalankan semua task satu per satu (sequential)."""
    print("\n" + "="*60)
    print("  MODE SEQUENTIAL (satu per satu)")
    print("="*60)
    hasil = {}
    lock = threading.Lock()
    mulai = time.time()

    task_hitung_prima(batas_prima, hasil, lock)
    task_sorting_data(data_sort, hasil, lock)
    task_hitung_faktorial(angka_faktorial, hasil, lock)
    task_statistik(data_statistik, hasil, lock)

    selesai = time.time()
    print(f"\n⏱  Total waktu Sequential: {selesai - mulai:.4f} detik\n")
    return selesai - mulai, hasil


def jalankan_parallel(batas_prima, data_sort, angka_faktorial, data_statistik):
    """Menjalankan semua task secara paralel (thread berbeda)."""
    print("\n" + "="*60)
    print("  MODE TASK PARALLELISM (berjalan bersamaan)")
    print("="*60)
    hasil = {}
    lock = threading.Lock()
    mulai = time.time()

    # Buat thread untuk masing-masing task yang BERBEDA
    t1 = threading.Thread(target=task_hitung_prima,
                          args=(batas_prima, hasil, lock),
                          name="Thread-Prima")
    t2 = threading.Thread(target=task_sorting_data,
                          args=(data_sort, hasil, lock),
                          name="Thread-Sort")
    t3 = threading.Thread(target=task_hitung_faktorial,
                          args=(angka_faktorial, hasil, lock),
                          name="Thread-Faktorial")
    t4 = threading.Thread(target=task_statistik,
                          args=(data_statistik, hasil, lock),
                          name="Thread-Statistik")

    # Mulai semua thread (task) BERSAMAAN
    for t in [t1, t2, t3, t4]:
        t.start()

    # Tunggu semua selesai
    for t in [t1, t2, t3, t4]:
        t.join()

    selesai = time.time()
    print(f"\n⏱  Total waktu Parallel: {selesai - mulai:.4f} detik\n")
    return selesai - mulai, hasil


if __name__ == "__main__":
    print("=" * 60)
    print("  TASK PARALLELISM DEMONSTRATION")
    print(f"  NRP   : 152024165")
    print(f"  Nama  : Handhika Adhitya Pranata")
    print("=" * 60)

    # Siapkan data input
    random.seed(42)
    BATAS_PRIMA     = 500
    DATA_SORT       = random.sample(range(1, 201), 50)
    ANGKA_FAKTORIAL = 500
    DATA_STATISTIK  = [random.gauss(50, 15) for _ in range(1000)]

    print(f"\nParameter Input:")
    print(f"  - Cari prima hingga  : {BATAS_PRIMA}")
    print(f"  - Data untuk sorting : {len(DATA_SORT)} elemen")
    print(f"  - Faktorial dari     : {ANGKA_FAKTORIAL}")
    print(f"  - Dataset statistik  : {len(DATA_STATISTIK)} sampel")

    # Jalankan sequential
    waktu_seq, _ = jalankan_sequential(BATAS_PRIMA, DATA_SORT, ANGKA_FAKTORIAL, DATA_STATISTIK)

    # Jalankan parallel
    waktu_par, hasil_par = jalankan_parallel(BATAS_PRIMA, DATA_SORT, ANGKA_FAKTORIAL, DATA_STATISTIK)

    # Ringkasan
    speedup = waktu_seq / waktu_par if waktu_par > 0 else 1
    print("=" * 60)
    print("  RINGKASAN HASIL")
    print("=" * 60)
    print(f"  Waktu Sequential : {waktu_seq:.4f} detik")
    print(f"  Waktu Parallel   : {waktu_par:.4f} detik")
    print(f"  Speedup          : {speedup:.2f}x lebih cepat")
    print()
    print(f"  Jumlah prima (s/d {BATAS_PRIMA})  : {len(hasil_par['prima'])}")
    print(f"  Data terurut (5 pertama) : {hasil_par['sorted'][:5]}")
    print(f"  {ANGKA_FAKTORIAL}! terdiri dari      : {len(str(hasil_par['faktorial']))} digit")
    print(f"  Statistik dataset:")
    for k, v in hasil_par['statistik'].items():
        print(f"    {k:10s}: {v}")
    print("=" * 60)
    print("  Task Parallelism: 4 tugas BERBEDA dieksekusi BERSAMAAN")
    print("  menggunakan Python Threading (concurrent execution)")
    print("=" * 60)

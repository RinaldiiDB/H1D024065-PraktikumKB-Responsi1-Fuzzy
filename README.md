# Sistem Fuzzy: Rekomendasi Kelayakan Saham

**Nama:** Rinaldi Dasa Bahtiar
**NIM:** H1D024065
**Mata Kuliah:** Praktikum Kecerdasan Buatan - Responsi 1

Sistem pendukung keputusan berbasis logika fuzzy untuk menganalisis kelayakan transaksi saham berdasarkan indikator teknikal dan bandarmology. Aplikasi ini menggunakan pustaka `scikit-fuzzy` untuk memproses logika fuzzy dan `Tkinter` untuk antarmuka grafis (GUI).

## Fitur Utama
- **Analisis Multi-Indikator**: Menggabungkan indikator teknikal (RSI, PSAR), volume, dan data bandarmology.
- **Antarmuka Modern**: Desain GUI bertema gelap (Dark Mode) yang bersih dan intuitif.
- **Hasil Instan**: Memberikan skor kelayakan (0-100) beserta rekomendasi aksi (Beli, Jual, atau Tahan).

## Prasyarat (Requirements)
Pastikan Anda memiliki Python terinstal di sistem Anda. Program ini memerlukan pustaka berikut:
- `numpy`
- `scikit-fuzzy`
- `tkinter` (biasanya sudah termasuk dalam instalasi Python standar)

### Instalasi Dependensi
Jalankan perintah berikut di terminal:
```bash
pip install numpy scikit-fuzzy
```

## Cara Penggunaan
1. Jalankan file utama:
   ```bash
   python fuzzy_saham_indikator_pasar.py
   ```
2. Masukkan nilai untuk setiap parameter input:
   - **Stochastic RSI**: Rentang 0-100 (0 = sangat jenuh jual, 100 = sangat jenuh beli).
   - **Trend Parabolic SAR**: Skala 0-100 (Mendekati 0 = Bearish, Mendekati 100 = Bullish).
   - **Skala Bandar Volume**: Skala 0-100 (0 = Distribusi besar, 100 = Akumulasi besar).
   - **Rasio Volume 20**: Rasio volume saat ini terhadap rata-rata 20 hari (100 = Normal, >150 = Spike).
3. Klik tombol **"Eksekusi Analisis"**.
4. Hasil analisis akan muncul di bagian bawah berupa skor dan rekomendasi warna.

## Logika Fuzzy
Sistem ini menggunakan 4 variabel input (Antecedent) dan 1 variabel output (Consequent):

### Variabel Input:
1. **Stochastic RSI**: `oversold`, `neutral`, `overbought`.
2. **Parabolic SAR**: `bearish`, `neutral`, `bullish`.
3. **Bandar Volume**: `distribusi`, `netral`, `akumulasi`.
4. **Volume 20**: `sepi`, `normal`, `spike`.

### Variabel Output:
- **Kelayakan**: `jual`, `tahan`, `beli`.

## ⚖️ Lisensi
Proyek ini dibuat untuk tujuan edukasi (Responsi Praktikum Kecerdasan Buatan).

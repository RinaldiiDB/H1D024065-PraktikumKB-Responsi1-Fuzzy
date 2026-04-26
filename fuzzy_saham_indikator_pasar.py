import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import tkinter as tk
from tkinter import ttk, messagebox

stoch_rsi = ctrl.Antecedent(np.arange(0, 101, 1), 'stoch_rsi')
psar = ctrl.Antecedent(np.arange(0, 101, 1), 'psar')
bandar_vol = ctrl.Antecedent(np.arange(0, 101, 1), 'bandar_vol')
vol_20 = ctrl.Antecedent(np.arange(0, 301, 1), 'vol_20')

kelayakan = ctrl.Consequent(np.arange(0, 101, 1), 'kelayakan')

stoch_rsi['oversold'] = fuzz.trapmf(stoch_rsi.universe, [0, 0, 15, 25])
stoch_rsi['neutral'] = fuzz.trapmf(stoch_rsi.universe, [20, 30, 70, 80])
stoch_rsi['overbought'] = fuzz.trapmf(stoch_rsi.universe, [75, 85, 100, 100])

psar['bearish'] = fuzz.trimf(psar.universe, [0, 0, 50])
psar['neutral'] = fuzz.trimf(psar.universe, [40, 50, 60])
psar['bullish'] = fuzz.trimf(psar.universe, [50, 100, 100])

bandar_vol['distribusi'] = fuzz.trimf(bandar_vol.universe, [0, 0, 45])
bandar_vol['netral'] = fuzz.trimf(bandar_vol.universe, [40, 50, 60])
bandar_vol['akumulasi'] = fuzz.trimf(bandar_vol.universe, [55, 100, 100])

vol_20['sepi'] = fuzz.trapmf(vol_20.universe, [0, 0, 50, 80])
vol_20['normal'] = fuzz.trimf(vol_20.universe, [70, 100, 130])
vol_20['spike'] = fuzz.trapmf(vol_20.universe, [120, 150, 300, 300])

kelayakan['jual'] = fuzz.trimf(kelayakan.universe, [0, 0, 45])
kelayakan['tahan'] = fuzz.trimf(kelayakan.universe, [35, 50, 65])
kelayakan['beli'] = fuzz.trimf(kelayakan.universe, [55, 100, 100])

rule1 = ctrl.Rule(stoch_rsi['oversold'] & psar['bullish'] & bandar_vol['akumulasi'] & vol_20['spike'], kelayakan['beli'])
rule2 = ctrl.Rule(bandar_vol['akumulasi'] & vol_20['spike'], kelayakan['beli'])
rule3 = ctrl.Rule(stoch_rsi['overbought'] | bandar_vol['distribusi'], kelayakan['jual'])
rule4 = ctrl.Rule(stoch_rsi['neutral'] & bandar_vol['netral'] & vol_20['normal'], kelayakan['tahan'])
rule5 = ctrl.Rule(psar['bearish'] & vol_20['sepi'], kelayakan['jual'])

sistem_kontrol = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
simulasi = ctrl.ControlSystemSimulation(sistem_kontrol)

def proses_analisis():
    try:
        val_rsi = float(entry_rsi.get())
        val_psar = float(entry_psar.get())
        val_bandar = float(entry_bandar.get())
        val_vol20 = float(entry_vol20.get())
        
        if not (0 <= val_rsi <= 100 and 0 <= val_psar <= 100 and 0 <= val_bandar <= 100 and 0 <= val_vol20 <= 300):
            messagebox.showwarning("Peringatan", "Cek kembali rentang nilai input Anda.")
            return

        simulasi.input['stoch_rsi'] = val_rsi
        simulasi.input['psar'] = val_psar
        simulasi.input['bandar_vol'] = val_bandar
        simulasi.input['vol_20'] = val_vol20
        
        simulasi.compute()
        skor = simulasi.output['kelayakan']

        if skor >= 60:
            rek, warna = "AKUMULASI BELI", "#2ea043"
        elif skor <= 40:
            rek, warna = "DISTRIBUSI / JUAL", "#da3633"
        else:
            rek, warna = "TAHAN (WAIT & SEE)", "#d29922"

        label_hasil.config(text=f"Skor Kelayakan: {skor:.2f}/100\n{rek}", fg=warna)
    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka desimal/bulat.")

root = tk.Tk()
root.title("Sistem Fuzzy: Analisis Saham")
root.geometry("1200x600")
root.configure(bg="#0d1117")

tk.Label(root, text="Rekomendasi Kelayakan Saham Berdasarkan Indikator Pasar", font=("Poppins", 14, "bold"), bg="#0d1117", fg="#58a6ff").pack(pady=15)

def create_input(label_text, tooltip):
    frame = tk.Frame(root, bg="#0d1117")
    frame.pack(pady=5)
    tk.Label(frame, text=label_text, bg="#0d1117", fg="#c9d1d9", font=("Poppins", 10)).pack(side=tk.LEFT)
    tk.Label(frame, text=tooltip, bg="#0d1117", fg="#8b949e", font=("Poppins", 8)).pack(side=tk.LEFT, padx=5)
    entry = tk.Entry(root, justify="center", bg="#161b22", fg="white", insertbackground="white")
    entry.pack()
    return entry

entry_rsi = create_input("Stochastic RSI:", "(0-100)")
entry_psar = create_input("Trend Parabolic SAR:", "(0=Bearish, 100=Bullish)")
entry_bandar = create_input("Skala Bandar Volume:", "(0=Distribusi, 100=Akumulasi)")
entry_vol20 = create_input("Rasio Volume 20:", "(100= MA20, Max 300)")

btn = tk.Button(root, text="Eksekusi Analisis", command=proses_analisis, bg="#238636", fg="white", font=("Poppins", 10, "bold"), relief="flat", padx=10, pady=5)
btn.pack(pady=20)

label_hasil = tk.Label(root, text="-", bg="#0d1117", fg="#8b949e", font=("Poppins", 12, "bold"))
label_hasil.pack()

root.mainloop()

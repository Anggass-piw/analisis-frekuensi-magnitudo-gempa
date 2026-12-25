# analisis-frekuensi-magnitudo-gempa

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis seismisitas: estimasi a dan b-value Gutenberg-Richter dengan MLE Aki-Utsu, fit hukum Omori untuk gempa susulan, dan visualisasi.

![Preview analisis-frekuensi-magnitudo-gempa](assets/preview.png)

## Struktur Proyek

```
analisis-frekuensi-magnitudo-gempa/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── bmkg_earthquakes.csv
├── notebooks/
│   ├── eda_seismisitas.ipynb
├── src/
│   ├── gutenberg_richter.py
│   ├── omori_decay.py
│   ├── plots.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/gutenberg_richter.py
python src/omori_decay.py
python src/plots.py
```

Notebook eksplorasi ada di `notebooks/eda_seismisitas.ipynb`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).

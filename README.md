# Tugas 2 Machine Learning — Decision Tree (Algoritma ID3)

Implementasi algoritma **Decision Tree (ID3)** menggunakan **Entropy** dan **Information Gain** pada dataset prediksi **Keterangan Stroke** ($N = 15$), lengkap dengan perhitungan manual, kode Python sederhana, visualisasi pohon keputusan, serta laporan LaTeX.

## Struktur File

- `dataset_stroke.csv` — Dataset Keterangan Stroke (15 data, 3 fitur: `Umur`, `Hipertensi`, `Diabetes`; target: `Ket. Stroke`).
- `decision_tree_id3.py` — Program Python sederhana untuk menghitung Entropy & Information Gain secara rekursif, mengekstrak *decision rules*, menghitung akurasi data latih, dan merender pohon keputusan.
- `decision_tree_id3.dot` & `decision_tree_id3.png` — File Graphviz dan visualisasi Decision Tree hasil program.
- `output_terminal.png` — Screenshot output terminal saat menjalankan `decision_tree_id3.py`.
- `perhitungan_manual.md` — Ringkasan perhitungan manual dalam format Markdown.
- `perhitungan_manual.tex` — Laporan LaTeX lengkap (perhitungan manual + kode program Python + lampiran screenshot hasil program), siap dikompilasi di Overleaf (`pdfLaTeX`).
- `tugas_ML.pdf` — Laporan PDF tugas.

## Cara Menjalankan Program

Pastikan Python 3, `pandas`, dan Graphviz (`dot`) sudah terpasang:

```bash
python3 decision_tree_id3.py
```

## Ringkasan Hasil

- **Root Node**: `Hipertensi` ($\text{Gain} = 0.0850$)
- **Jumlah Aturan Keputusan**: 7 *decision rules*
- **Akurasi Data Latih**: **11/15 (73.33%)** (*Bayes optimal* untuk dataset ini karena terdapat beberapa baris berfitur identik dengan label berbeda)

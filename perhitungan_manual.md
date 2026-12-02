# Perhitungan Manual Decision Tree (Algoritma ID3)

Dokumen ini berisi perhitungan manual **Entropy** dan **Information Gain** untuk menentukan *Root Node*, *Sub-tree* seterusnya, hingga terbentuk *Decision Tree* lengkap pada dataset **Keterangan Stroke** (`tugas.png`).

---

## 1. Dataset

| Id | Umur | Hipertensi | Diabetes | Ket. Stroke |
| :-: | :-: | :-: | :-: | :-: |
| 001 | Dewasa | Ya | Positif | Tidak |
| 002 | Tua | Tidak | Negatif | Ya |
| 003 | Tua | Ya | Positif | Ya |
| 004 | Tua | Tidak | Negatif | Tidak |
| 005 | Tua | Ya | Negatif | Ya |
| 006 | Tua | Tidak | Positif | Tidak |
| 007 | Tua | Ya | Positif | Ya |
| 008 | Tua | Ya | Negatif | Tidak |
| 009 | Muda | Ya | Positif | Tidak |
| 010 | Dewasa | Tidak | Negatif | Ya |
| 011 | Tua | Ya | Positif | Tidak |
| 012 | Tua | Tidak | Positif | Ya |
| 013 | Tua | Tidak | Positif | Ya |
| 014 | Tua | Tidak | Positif | Ya |
| 015 | Tua | Ya | Negatif | Tidak |

Total data ($N$) = **15** kasus, terdiri dari:
- **Ket. Stroke = Ya**: 8 kasus (ID: `002, 003, 005, 007, 010, 012, 013, 014`)
- **Ket. Stroke = Tidak**: 7 kasus (ID: `001, 004, 006, 008, 009, 011, 015`)

---

## 2. Rumus yang Digunakan

1. **Entropy** (sesuai slide `rumus.png`):
   $$\text{Entropy}(S) = \sum_{i=1}^{n} -p_i \cdot \log_2(p_i)$$
   dengan $S$ = himpunan kasus, $n$ = jumlah kelas target (`Ya` dan `Tidak`), dan $p_i$ = proporsi kelas ke-$i$ terhadap $S$.

2. **Information Gain**:
   $$\text{Gain}(S, A) = \text{Entropy}(S) - \sum_{v \in \text{Nilai}(A)} \frac{|S_v|}{|S|} \cdot \text{Entropy}(S_v)$$
   Atribut dengan nilai **Gain tertinggi** dipilih sebagai *Root Node* maupun *Sub-tree* pada setiap iterasi.

---

## 3. Iterasi 1 — Menentukan Root Node (Seluruh Data, $N = 15$)

### A. Menghitung Entropy Total

$$\text{Entropy}(S) = -\frac{8}{15}\log_2\left(\frac{8}{15}\right) - \frac{7}{15}\log_2\left(\frac{7}{15}\right)$$
$$\text{Entropy}(S) = 0.4837 + 0.5131 = \mathbf{0.9968}$$

### B. Menghitung Entropy & Gain Tiap Atribut

| Atribut | Nilai | Jumlah ($|S_v|$) | Ya | Tidak | $\text{Entropy}(S_v)$ | $\frac{|S_v|}{15} \times \text{Entropy}(S_v)$ | **Gain** |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Total** | — | **15** | **8** | **7** | **0.9968** | — | — |
| **Umur** | Muda | 1 | 0 | 1 | 0.0000 | 0.0000 | **0.0796** |
| | Dewasa | 2 | 1 | 1 | 1.0000 | 0.1333 | |
| | Tua | 12 | 7 | 5 | 0.9799 | 0.7839 | |
| **Hipertensi** | Ya | 8 | 3 | 5 | 0.9544 | 0.5090 | **0.0850** |
| | Tidak | 7 | 5 | 2 | 0.8631 | 0.4028 | |
| **Diabetes** | Positif | 9 | 5 | 4 | 0.9911 | 0.5946 | **0.0021** |
| | Negatif | 6 | 3 | 3 | 1.0000 | 0.4000 | |

**Rincian perhitungan:**
- **Umur**:
  - $\text{Entropy}(\text{Muda}) = -\frac{0}{1}\log_2\frac{0}{1} - \frac{1}{1}\log_2\frac{1}{1} = 0$
  - $\text{Entropy}(\text{Dewasa}) = -\frac{1}{2}\log_2\frac{1}{2} - \frac{1}{2}\log_2\frac{1}{2} = 1.0000$
  - $\text{Entropy}(\text{Tua}) = -\frac{7}{12}\log_2\frac{7}{12} - \frac{5}{12}\log_2\frac{5}{12} = 0.4536 + 0.5263 = 0.9799$
  - $\text{Gain}(S, \text{Umur}) = 0.9968 - \left(\frac{1}{15}(0) + \frac{2}{15}(1.0000) + \frac{12}{15}(0.9799)\right) = 0.9968 - 0.9172 = \mathbf{0.0796}$

- **Hipertensi**:
  - $\text{Entropy}(\text{Ya}) = -\frac{3}{8}\log_2\frac{3}{8} - \frac{5}{8}\log_2\frac{5}{8} = 0.5306 + 0.4238 = 0.9544$
  - $\text{Entropy}(\text{Tidak}) = -\frac{5}{7}\log_2\frac{5}{7} - \frac{2}{7}\log_2\frac{2}{7} = 0.3467 + 0.5164 = 0.8631$
  - $\text{Gain}(S, \text{Hipertensi}) = 0.9968 - \left(\frac{8}{15}(0.9544) + \frac{7}{15}(0.8631)\right) = 0.9968 - 0.9118 = \mathbf{0.0850}$

- **Diabetes**:
  - $\text{Entropy}(\text{Positif}) = -\frac{5}{9}\log_2\frac{5}{9} - \frac{4}{9}\log_2\frac{4}{9} = 0.4711 + 0.5200 = 0.9911$
  - $\text{Entropy}(\text{Negatif}) = -\frac{3}{6}\log_2\frac{3}{6} - \frac{3}{6}\log_2\frac{3}{6} = 1.0000$
  - $\text{Gain}(S, \text{Diabetes}) = 0.9968 - \left(\frac{9}{15}(0.9911) + \frac{6}{15}(1.0000)\right) = 0.9968 - 0.9946 = \mathbf{0.0021}$

> **Kesimpulan Iterasi 1:** Atribut dengan Gain tertinggi adalah **`Hipertensi`** ($\text{Gain} = 0.0850$). Maka **`Hipertensi`** ditetapkan sebagai **Root Node**, bercabang menjadi `Hipertensi = Ya` dan `Hipertensi = Tidak`.

---

## 4. Iterasi 2 — Cabang `Hipertensi = Ya` ($N = 8$)

Data pada cabang ini: ID `001, 003, 005, 007, 008, 009, 011, 015` (**Ya = 3, Tidak = 5**, $\text{Entropy} = 0.9544$).
Atribut tersisa: `Umur` dan `Diabetes`.

| Atribut | Nilai | Jumlah | Ya | Tidak | $\text{Entropy}(S_v)$ | $\frac{|S_v|}{8} \times \text{Entropy}(S_v)$ | **Gain** |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Total** | — | **8** | **3** | **5** | **0.9544** | — | — |
| **Umur** | Muda | 1 | 0 | 1 | 0.0000 | 0.0000 | **0.2044** |
| | Dewasa | 1 | 0 | 1 | 0.0000 | 0.0000 | |
| | Tua | 6 | 3 | 3 | 1.0000 | 0.7500 | |
| **Diabetes** | Positif | 5 | 2 | 3 | 0.9710 | 0.6068 | **0.0032** |
| | Negatif | 3 | 1 | 2 | 0.9183 | 0.3444 | |

- $\text{Gain}(\text{Umur}) = 0.9544 - \left(\frac{1}{8}(0) + \frac{1}{8}(0) + \frac{6}{8}(1.0000)\right) = 0.9544 - 0.7500 = \mathbf{0.2044}$
- $\text{Gain}(\text{Diabetes}) = 0.9544 - \left(\frac{5}{8}(0.9710) + \frac{3}{8}(0.9183)\right) = 0.9544 - 0.9512 = \mathbf{0.0032}$

> **Kesimpulan Cabang `Hipertensi = Ya`:** Atribut terpilih adalah **`Umur`** ($\text{Gain} = 0.2044$):
> - `Umur = Muda` (ID `009`): Ya = 0, Tidak = 1 ($\text{Entropy} = 0$) $\rightarrow$ **Leaf Node: Ket. Stroke = Tidak**
> - `Umur = Dewasa` (ID `001`): Ya = 0, Tidak = 1 ($\text{Entropy} = 0$) $\rightarrow$ **Leaf Node: Ket. Stroke = Tidak**
> - `Umur = Tua` (ID `003, 005, 007, 008, 011, 015`): Ya = 3, Tidak = 3 ($\text{Entropy} = 1.0000$) $\rightarrow$ **Lanjut ke Iterasi 2.1**

### Iterasi 2.1 — Cabang `Hipertensi = Ya` $\rightarrow$ `Umur = Tua` ($N = 6$)

Atribut tersisa hanya **`Diabetes`** ($\text{Entropy}(S) = 1.0000$):

| Atribut | Nilai | Jumlah | Ya | Tidak | $\text{Entropy}(S_v)$ | $\frac{|S_v|}{6} \times \text{Entropy}(S_v)$ | **Gain** |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Diabetes** | Positif | 3 | 2 | 1 | 0.9183 | 0.4591 | **0.0817** |
| | Negatif | 3 | 1 | 2 | 0.9183 | 0.4591 | |

- $\text{Gain}(\text{Diabetes}) = 1.0000 - \left(\frac{3}{6}(0.9183) + \frac{3}{6}(0.9183)\right) = 1.0000 - 0.9183 = \mathbf{0.0817}$

Karena semua atribut sudah habis, keputusan diambil berdasarkan **kelas mayoritas**:
- `Diabetes = Positif` (ID `003, 007, 011`: Ya = 2, Tidak = 1) $\rightarrow$ **Leaf Node: Ket. Stroke = Ya**
- `Diabetes = Negatif` (ID `005, 008, 015`: Ya = 1, Tidak = 2) $\rightarrow$ **Leaf Node: Ket. Stroke = Tidak**

---

## 5. Iterasi 3 — Cabang `Hipertensi = Tidak` ($N = 7$)

Data pada cabang ini: ID `002, 004, 006, 010, 012, 013, 014` (**Ya = 5, Tidak = 2**, $\text{Entropy} = 0.8631$).
Atribut tersisa: `Umur` dan `Diabetes`.

| Atribut | Nilai | Jumlah | Ya | Tidak | $\text{Entropy}(S_v)$ | $\frac{|S_v|}{7} \times \text{Entropy}(S_v)$ | **Gain** |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Total** | — | **7** | **5** | **2** | **0.8631** | — | — |
| **Umur** | Dewasa | 1 | 1 | 0 | 0.0000 | 0.0000 | **0.0760** |
| | Tua | 6 | 4 | 2 | 0.9183 | 0.7871 | |
| **Diabetes** | Positif | 4 | 3 | 1 | 0.8113 | 0.4636 | **0.0060** |
| | Negatif | 3 | 2 | 1 | 0.9183 | 0.3936 | |

*(Catatan: Tidak ada data dengan `Umur = Muda` pada cabang `Hipertensi = Tidak`.)*

- $\text{Gain}(\text{Umur}) = 0.8631 - \left(\frac{1}{7}(0) + \frac{6}{7}(0.9183)\right) = 0.8631 - 0.7871 = \mathbf{0.0760}$
- $\text{Gain}(\text{Diabetes}) = 0.8631 - \left(\frac{4}{7}(0.8113) + \frac{3}{7}(0.9183)\right) = 0.8631 - 0.8571 = \mathbf{0.0060}$

> **Kesimpulan Cabang `Hipertensi = Tidak`:** Atribut terpilih adalah **`Umur`** ($\text{Gain} = 0.0760$):
> - `Umur = Dewasa` (ID `010`): Ya = 1, Tidak = 0 ($\text{Entropy} = 0$) $\rightarrow$ **Leaf Node: Ket. Stroke = Ya**
> - `Umur = Tua` (ID `002, 004, 006, 012, 013, 014`): Ya = 4, Tidak = 2 ($\text{Entropy} = 0.9183$) $\rightarrow$ **Lanjut ke Iterasi 3.1**

### Iterasi 3.1 — Cabang `Hipertensi = Tidak` $\rightarrow$ `Umur = Tua` ($N = 6$)

Atribut tersisa hanya **`Diabetes`** ($\text{Entropy}(S) = 0.9183$):

| Atribut | Nilai | Jumlah | Ya | Tidak | $\text{Entropy}(S_v)$ | $\frac{|S_v|}{6} \times \text{Entropy}(S_v)$ | **Gain** |
| :--- | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **Diabetes** | Positif | 4 | 3 | 1 | 0.8113 | 0.5409 | **0.0441** |
| | Negatif | 2 | 1 | 1 | 1.0000 | 0.3333 | |

- $\text{Gain}(\text{Diabetes}) = 0.9183 - \left(\frac{4}{6}(0.8113) + \frac{2}{6}(1.0000)\right) = 0.9183 - 0.8742 = \mathbf{0.0441}$

Karena semua atribut sudah habis, keputusan diambil berdasarkan **kelas mayoritas**:
- `Diabetes = Positif` (ID `006, 012, 013, 014`: Ya = 3, Tidak = 1) $\rightarrow$ **Leaf Node: Ket. Stroke = Ya**
- `Diabetes = Negatif` (ID `002, 004`: Ya = 1, Tidak = 1) $\rightarrow$ Jumlah kelas **seri (1:1)** karena ID `002` dan `004` memiliki kombinasi fitur identik `(Tua, Tidak, Negatif)` dengan label berbeda. Mengikuti kelas mayoritas node *parent* (`Umur = Tua`: Ya = 4, Tidak = 2), maka ditetapkan **Leaf Node: Ket. Stroke = Ya**.

---

## 6. Ringkasan Aturan Keputusan (*Decision Rules*)

1. **IF** `Hipertensi = Ya` **AND** `Umur = Muda` **THEN** `Ket. Stroke = Tidak` *(1/1)*
2. **IF** `Hipertensi = Ya` **AND** `Umur = Dewasa` **THEN** `Ket. Stroke = Tidak` *(1/1)*
3. **IF** `Hipertensi = Ya` **AND** `Umur = Tua` **AND** `Diabetes = Positif` **THEN** `Ket. Stroke = Ya` *(2/3)*
4. **IF** `Hipertensi = Ya` **AND** `Umur = Tua` **AND** `Diabetes = Negatif` **THEN** `Ket. Stroke = Tidak` *(2/3)*
5. **IF** `Hipertensi = Tidak` **AND** `Umur = Dewasa` **THEN** `Ket. Stroke = Ya` *(1/1)*
6. **IF** `Hipertensi = Tidak` **AND** `Umur = Tua` **AND** `Diabetes = Positif` **THEN** `Ket. Stroke = Ya` *(3/4)*
7. **IF** `Hipertensi = Tidak` **AND** `Umur = Tua` **AND** `Diabetes = Negatif` **THEN** `Ket. Stroke = Ya` *(1/2, seri — mengikuti mayoritas parent)*

> **Akurasi Training:** **11/15 (73.33%)**. Nilai ini merupakan akurasi maksimum teoritis (*Bayes optimal*) untuk dataset ini karena terdapat 4 pasangan/kelompok baris dengan nilai atribut identik tetapi label target bertolak belakang (`002` vs `004`, `006` vs `012–014`, `005` vs `008/015`, dan `011` vs `003/007`).


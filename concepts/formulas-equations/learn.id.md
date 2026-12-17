# Rumus Kimia dan Persamaan Simbolik (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.fundamentals.formulas-equations`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `chemistry.fundamentals.atomic-structure`, `chemistry.fundamentals.chemical-bonding`

## 1. Notasi Kimia, Rumus Empiris, dan Rumus Molekul

**Rumus kimia** menyajikan identitas unsur dan komposisi atom suatu zat mengikuti aturan IUPAC (Red Book Bab IR-4): lambang unsur diurutkan berdasarkan keelektronegatifan (unsur kurang elektronegatif ditulis lebih dulu pada senyawa biner anorganik) atau alfanumerik, disertai **subskrip (angka indeks)** di kanan bawah, tanda kurung `(...)` untuk gugus berulang (misalnya $\mathrm{M}(\mathrm{XY}_2)_3$ berisi 1 M, 3 X, dan 6 Y), serta superskrip muatan ion di kanan atas.

- **Rumus Empiris:** Menyatakan perbandingan bilangan bulat positif paling sederhana antaratom unsur dalam suatu senyawa (FPB semua indeks = 1). Senyawa ionik selalu dinyatakan dengan rumus empiris (satuan rumus).
- **Rumus Molekul:** Menyatakan jumlah atom sebenarnya dalam satu molekul diskret, berupa kelipatan bilangan bulat positif $k$ dari rumus empiris:

$$k = \frac{M_{\mathrm{molekul}}}{M_{\mathrm{empiris}}}, \qquad k \in \mathbb{Z}_{>0}$$

- **Rumus Struktur:** Memperlihatkan keterhubungan antaratom untuk membedakan isomer yang memiliki rumus molekul sama.

**Contoh Fiktif:** Suatu senyawa molekuler fiktif terdiri atas 50,0% massa unsur A (massa molar 40,0 g mol⁻¹) dan 50,0% massa unsur B (massa molar 20,0 g mol⁻¹), dengan massa molar molekul 160,0 g mol⁻¹. Pada basis 100,0 g: $n_{\mathrm{A}} = 50,0/40,0 = 1,25\text{ mol}$ dan $n_{\mathrm{B}} = 50,0/20,0 = 2,50\text{ mol}$, sehingga perbandingan terkecilnya 1 : 2 (rumus empiris $\mathrm{AB}_2$, massa molar empiris 80,0 g mol⁻¹). Karena $k = 160,0 / 80,0 = 2$, rumus molekulnya adalah $\mathrm{A}_2\mathrm{B}_4$.

## 2. Kekekalan Atom, Kekekalan Massa, Koefisien vs. Subskrip

Dalam reaksi kimia klasik (non-nuklir), atom-atom ditata ulang ikatannya tanpa diciptakan atau dimusnahkan sehingga jumlah atom setiap unsur dan massa molar total kekal:

$$\sum_{j=1}^{R} c_j\,a_{ij} = \sum_{l=1}^{P} d_l\,b_{il}, \qquad \sum_{j=1}^{R} c_j M_j = \sum_{l=1}^{P} d_l M_l$$

- **Subskrip (angka indeks)** menentukan identitas zat dan **tidak pernah boleh diubah** saat menyetarakan persamaan.
- **Koefisien stoikiometri** di depan rumus mengatur banyaknya satuan rumus yang terlibat; penyetaraan hanya menyesuaikan koefisien.

## 3. Penyetaraan Matematis dengan Sistem Persamaan Linear

Persamaan reaksi simbolik disetarakan secara eksak dengan menuliskan konservasi setiap unsur sebagai sistem linear homogen $\mathbf{A}\,\mathbf{x} = \mathbf{0}$ (kolom pereaksi positif, kolom produk negatif) dan mencari ruang nol (*null space*) melalui eliminasi Gauss–Jordan atas bilangan rasional:

- **Contoh Fiktif 1:** $\mathrm{X}_2 + \mathrm{Y}_2 \to \mathrm{XY}_3$ setara unik menjadi $\mathrm{X}_2 + 3\,\mathrm{Y}_2 \to 2\,\mathrm{XY}_3$ (kekal: 2 X, 6 Y).
- **Contoh Fiktif 2:** $\mathrm{A}_2\mathrm{B}_3 + \mathrm{C} \to \mathrm{A} + \mathrm{CB}_2$ setara unik menjadi $2\,\mathrm{A}_2\mathrm{B}_3 + 3\,\mathrm{C} \to 4\,\mathrm{A} + 3\,\mathrm{CB}_2$ (kekal: 4 A, 6 B, 3 C).
- **Contoh Fiktif 3:** $\mathrm{P}_3\mathrm{Q}_8 + \mathrm{R}_2 \to \mathrm{PR}_2 + \mathrm{Q}_2\mathrm{R}$ setara unik menjadi $\mathrm{P}_3\mathrm{Q}_8 + 5\,\mathrm{R}_2 \to 3\,\mathrm{PR}_2 + 4\,\mathrm{Q}_2\mathrm{R}$ (kekal: 3 P, 8 Q, 10 R).

Jika dimensi ruang nol adalah 0 (misalnya $\mathrm{X}_2 \to \mathrm{Y}_2$), persamaan mustahil disetarakan. Jika dimensi ruang nol $\ge 2$, persamaan merupakan gabungan beberapa reaksi independen sehingga memiliki tak hingga banyak himpunan koefisien.

## 4. Miskonsepsi Umum, Asumsi, dan Keterbatasan

1. **Mengubah subskrip agar jumlah atom cocok:** Keliru karena mengubah jenis senyawa.
2. **Mengira jumlah total molekul selalu kekal:** Yang selalu kekal adalah jumlah atom tiap unsur dan massa total, bukan jumlah molekul (4 molekul menjadi 2 molekul pada $\mathrm{X}_2 + 3\,\mathrm{Y}_2 \to 2\,\mathrm{XY}_3$).
3. **Asumsi dan Batasan:** Berlaku hanya untuk reaksi kimia klasik non-nuklir (mengabaikan defek massa relativistik $\Delta E/c^2$) dan zat berkomposisi stoikiometri tetap (tidak mencakup padatan non-stoikiometrik).

# Ikatan Kimia (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.fundamentals.chemical-bonding`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `chemistry.fundamentals.atomic-structure`, `chemistry.fundamentals.periodic-trends`

## 1. Spektrum Ikatan: Ion, Kovalen, dan Logam

Ikatan kimia terbentuk karena interaksi antarelektron dan inti menurunkan energi total sistem dibandingkan atom-atom terpisah. Alih-alih kotak terpisah yang kaku, ikatan kimia berada pada spektrum kontinu antara tiga model batas:
- **Ikatan Ion:** Tarikan elektrostatik tak berarah antara kation dan anion dalam kisi kristal tiga dimensi yang distabilkan oleh energi kisi (bukan molekul ionik tunggal yang terpisah).
- **Ikatan Kovalen:** Penggunaan bersama pasangan elektron sehingga kerapatan elektron tinggi terkumpul di antara dua inti atom (ikatan tunggal, rangkap dua, rangkap tiga, serta kovalen koordinasi ketika kedua elektron berasal dari satu atom donor).
- **Ikatan Logam:** Elektron valensi terdelokalisasi bebas melintasi kisi ion logam positif ("lautan elektron" pada tingkat pengantar, disempurnakan oleh teori pita kuantum), yang menjelaskan kilap, kelenturan, dan daya hantar listrik logam.

## 2. Struktur Lewis, Muatan Formal, dan Resonansi

**Struktur Lewis** menggambarkan elektron valensi sebagai pasangan elektron ikatan (PEI) dan pasangan elektron bebas (PEB). Untuk menilai struktur Lewis terbaik, digunakan **muatan formal**:

$$q_f = V - N_{\mathrm{nb}} - \frac{1}{2} N_{\mathrm{b}}$$

dengan $V$ jumlah elektron valensi atom netral, $N_{\mathrm{nb}}$ jumlah elektron non-ikatan, dan $N_{\mathrm{b}}$ jumlah elektron ikatan. Struktur paling disukai meminimalkan $|q_f|$ dan menempatkan muatan formal negatif pada atom yang lebih elektronegatif.

Jika terdapat lebih dari satu struktur Lewis sah dengan susunan atom sama (misalnya ozon $\mathrm{O}_3$ atau $\mathrm{CO}_3^{2-}$), molekul sebenarnya adalah satu **hibrida resonansi** tunggal dengan elektron terdelokalisasi—bukan molekul yang berubah-ubah bolak-balik. Pengecualian aturan oktet meliputi spesies kekurangan elektron ($\mathrm{BF}_3$), radikal berelektron ganjil ($\mathrm{NO}$), dan spesies hiperkoordinat periode 3 ke atas ($\mathrm{SF}_6$, $\mathrm{PF}_5$).

## 3. Kepolaran Ikatan dan Kepolaran Molekul

Perbedaan keelektronegatifan $\Delta\chi = |\chi_A - \chi_B|$ menggeser kerapatan elektron ke atom lebih elektronegatif sehingga muncul muatan parsial dan **momen dipol**:

$$\mu = q\,r$$

dalam satuan SI coulomb-meter (C m) atau debye (D), dengan 1 D ≈ 3,335 640 952 × 10⁻³⁰ C m. Karakter ionik fraksional empiris Pauling berubah secara mulus:

$$f_{\mathrm{ionic}} = 1 - \exp\!\left(-\frac{1}{4}(\Delta\chi)^2\right)$$

Patokan kelas (Δχ < 0,4 nonpolar, 0,4 ≤ Δχ < 1,7 kovalen polar, Δχ ≥ 1,7 cenderung ionik) hanyalah panduan kasar. **Contoh Hipotetis:** Ikatan hipotetis dengan $\chi_A = 2,1$ dan $\chi_B = 3,0$ memiliki $\Delta\chi = 0,9$ ($f_{\mathrm{ionic}} \approx 0,1833$ atau 18,33%, kovalen polar); jika muatan parsial $q = 0,20\,e$ dan panjang ikatan 125,0 pm, maka $\mu \approx 4,005\,44 \times 10^{-30}\text{ C m} \approx 1,2008\text{ D}$.

Sementara itu, **kepolaran molekul** ditentukan oleh penjumlahan vektor seluruh dipol ikatan: $\mathrm{CO}_2$ linear dan $\mathrm{CCl}_4$ tetrahedral bersifat nonpolar karena dipol ikatannya saling meniadakan, sedangkan $\mathrm{H}_2\mathrm{O}$ bengkok dan $\mathrm{NH}_3$ piramida trigonal bersifat polar.

## 4. Geometri Molekul dan Pengantar Teori VSEPR

**Teori VSEPR** (tolakan pasangan elektron kulit valensi) memprediksi bentuk molekul golongan utama $\mathrm{AX}_m\mathrm{E}_n$ berdasarkan bilangan sterik $SN = m + n$:

| SN | Kelas | Geometri Domain Elektron | Geometri Molekul | Sudut Ideal |
| :---: | :---: | :--- | :--- | :--- |
| 2 | AX₂ | Linear | Linear | 180° |
| 3 | AX₃ / AX₂E | Trigonal planar | Trigonal planar / Bengkok | 120° / < 120° |
| 4 | AX₄ / AX₃E / AX₂E₂ | Tetrahedral | Tetrahedral / Piramida trigonal / Bengkok | 109,47° / < 109,5° / ≪ 109,5° |
| 5 | AX₅ / AX₄E / AX₃E₂ / AX₂E₃ | Bipiramida trigonal | Bipiramida trig. / Jungkat-jungkit / Bentuk-T / Linear | 90°, 120° |
| 6 | AX₆ / AX₅E / AX₄E₂ | Oktahedral | Oktahedral / Piramida segiempat / Segiempat planar | 90° |

Urutan kekuatan tolakan domain adalah PEB–PEB > PEB–PEI > PEI–PEI, sehingga keberadaan PEB memperkecil sudut ikatan (contoh: $\mathrm{CH}_4$ 109,47°, tertekan pada $\mathrm{NH}_3$, dan semakin mengecil menjadi 104,5° pada $\mathrm{H}_2\mathrm{O}$).

## 5. Gaya Antarmolekul, Asumsi, dan Keterbatasan Model

- **Gaya Dispersi London:** Terjadi pada semua atom/molekul akibat dipol sesaat-terimbas; menguat seiring jumlah elektron dan polarisabilitas.
- **Interaksi Dipol–Dipol:** Tarikan antar-molekul polar permanen.
- **Ikatan Hidrogen (IUPAC 2011):** Interaksi terarah $\mathrm{X-H\cdots Y-Z}$ antara hidrogen yang terikat kovalen pada donor elektronegatif X dan akseptor kaya elektron Y (umumnya N, O, F).
- **Interaksi Ion–Dipol:** Tarikan antara ion bermuatan dan pelarut polar.

**Asumsi, Keterbatasan, dan Miskonsepsi:** Model muatan titik pada dipol hanyalah pendekatan distribusi muatan kontinu, dan VSEPR mengasumsikan inti atom golongan utama berbentuk sferis. Struktur Lewis gagal menjelaskan sifat paramagnetik $\mathrm{O}_2$ (memerlukan teori Orbital Molekul), dan VSEPR sederhana tidak berlaku umum bagi kompleks logam transisi. Saat air mendidih, yang putus adalah ikatan hidrogen antarmolekul, bukan ikatan kovalen O–H di dalam molekul air.

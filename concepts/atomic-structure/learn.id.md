# Struktur Atom (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.fundamentals.atomic-structure`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `physics.measurement.si-units`

## 1. Gambaran Dasar Struktur Atom

**Atom** adalah satuan terkecil suatu unsur kimia yang mempertahankan identitas muatan inti unsur tersebut. Setiap atom tersusun atas dua bagian utama dengan skala ukuran sangat berbeda: **inti atom** (nukleus) yang sangat kecil, padat, dan bermuatan positif di pusat atom, serta wilayah **elektron** bermuatan negatif yang jauh lebih luas di sekelilingnya dan mengikuti mekanika kuantum. Diameter atom berada pada orde 10⁻¹⁰ m (sekitar 100–500 pm), sedangkan ukuran inti atom empat hingga lima orde lebih kecil (sekitar 10⁻¹⁵–10⁻¹⁴ m), sehingga lebih dari 99,9% massa atom terpusat di inti.

## 2. Proton, Neutron, dan Elektron

Dalam kimia dasar non-nuklir, atom tersusun atas tiga partikel subatomik: **proton** (p⁺), **neutron** (n⁰), dan **elektron** (e⁻). Proton dan neutron di dalam inti disebut **nukleon**. Nilai rekomendasi **CODATA 2022** adalah:

| Partikel | Simbol | Muatan Listrik (C) | Muatan Relatif | Massa Diam (kg) | Massa Diam (u / Da) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Proton | p⁺ | +1,602 176 634 × 10⁻¹⁹ (eksak) | +1 | 1,672 621 925 95(52) × 10⁻²⁷ | 1,007 276 466 5789(83) |
| Neutron | n⁰ | 0 | 0 | 1,674 927 500 56(85) × 10⁻²⁷ | 1,008 664 916 06(40) |
| Elektron | e⁻ | −1,602 176 634 × 10⁻¹⁹ (eksak) | −1 | 9,109 383 7139(28) × 10⁻³¹ | 5,485 799 090 441(97) × 10⁻⁴ |

**Satuan massa atom terpadu** (`u` atau **dalton**, `Da`) didefinisikan sebagai 1/12 massa diam satu atom karbon-12 ($^{12}\mathrm{C}$) netral tak terikat pada keadaan dasar inti dan elektroniknya:

$$m_{\mathrm{u}} = 1\,\mathrm{u} = 1\,\mathrm{Da} = \frac{m_{\mathrm{a}}(^{12}\mathrm{C})}{12} = 1.660\,539\,068\,92(52) \times 10^{-27}\,\mathrm{kg}$$

Karena rasio massa proton terhadap elektron adalah 1836,152 673 426(32), massa atom ditentukan hampir seluruhnya oleh inti, sedangkan sifat kimia dan ikatan ditentukan oleh elektron. Selain itu, massa atom terikat sedikit lebih kecil daripada jumlah massa partikel bebas penyusunnya (untuk karbon-12, 6 proton + 6 neutron + 6 elektron berjumlah sekitar 12,098 940 u, selisih 0,098 940 u yang bersesuaian dengan energi ikat inti $\Delta E = \Delta m\,c^2$).

## 3. Nomor Atom, Nomor Massa, Nuklida, Isotop, dan Ion

Suatu **nuklida** dilambangkan sebagai ${}^{A}_{Z}\mathrm{E}^{q}$:

- **Nomor atom ($Z$):** Jumlah proton di dalam inti (bilangan bulat 1–118), yang menentukan identitas unsur kimia.
- **Nomor massa ($A$):** Jumlah total proton ($Z$) dan neutron ($N$) di dalam inti:

$$A = Z + N \quad \Longleftrightarrow \quad N = A - Z$$

- **Isotop:** Nuklida dari unsur yang sama (nilai $Z$ sama), tetapi berbeda jumlah neutron $N$ sehingga nomor massanya $A$ berbeda (contoh: $^{12}_{6}\mathrm{C}$, $^{13}_{6}\mathrm{C}$, dan $^{14}_{6}\mathrm{C}$).
- **Ion:** Atom bermuatan listrik akibat jumlah elektron $N_e$ berbeda dari jumlah proton $Z$, dengan muatan total:

$$Q = (Z - N_e)\,e = q\,e$$

Pada atom netral, $N_e = Z$ ($q = 0$). **Kation** bermuatan positif ($q > 0$, contoh $Z=1, A=1, q=+1$ memiliki 1 proton, 0 neutron, 0 elektron). **Anion** bermuatan negatif ($q < 0$, contoh $Z=8, A=18, q=-2$ memiliki 8 proton, 10 neutron, 10 elektron).

## 4. Massa Atom Relatif ($A_{\mathrm{r}}$) dan Bobot Atom Standar

**Massa atom relatif** (disebut pula bobot atom) adalah besaran **tak berdimensi** (satuan `1`) berupa perbandingan massa rata-rata atom suatu unsur dalam sampel $P$ terhadap $m_{\mathrm{u}}$. Untuk campuran isotop dengan fraksi kelimpahan $x(^{i}E, P)$ yang berjumlah 1:

$$A_{\mathrm{r}}(E, P) = \sum_{i} x(^{i}E, P)\,A_{\mathrm{r}}(^{i}E)$$

Karena kelimpahan isotop alami bervariasi antar sumber geologis, CIAAW IUPAC menyatakan bobot atom standar $A_{\mathrm{r}}^{\circ}(E)$ untuk sejumlah unsur (seperti H, B, C, N, O, Si, S, Cl, Ar, Pb) dalam bentuk **interval** $[a, b]$.

**Contoh Perhitungan (Unsur Fiktif Q):** Misalkan unsur fiktif Q terdiri atas dua isotop dalam suatu sampel: $^{20}\mathrm{Q}$ dengan $A_{\mathrm{r}} = 19,992$ (fraksi 0,75) dan $^{22}\mathrm{Q}$ dengan $A_{\mathrm{r}} = 21,991$ (fraksi 0,25). Maka:

$$A_{\mathrm{r}}(\mathrm{Q}) = (0.75)(19.992) + (0.25)(21.991) = 14.994 + 5.49775 = 20.49175$$

## 5. Konfigurasi Elektron dan Pengantar Orbital Atom

Dalam mekanika kuantum, elektron berada pada **orbital atom**—yaitu daerah distribusi peluang $|\psi(\mathbf{r})|^2$, bukan lintasan melingkar kaku. Setiap keadaan elektron dicirikan oleh empat bilangan kuantum: utama ($n = 1, 2, 3, \dots$, kapasitas kulit $2n^2$), azimut ($l = 0, \dots, n-1$ yang menentukan subkulit s, p, d, f), magnetik ($m_l = -l, \dots, +l$, sebanyak $2l+1$ orbital), dan spin ($m_s = \pm\tfrac{1}{2}$).

Penyusunan konfigurasi elektron keadaan dasar mengikuti tiga prinsip:
1. **Asas Larangan Pauli:** Tidak ada dua elektron dalam satu atom yang boleh memiliki keempat bilangan kuantum yang sama; satu orbital maksimum berisi 2 elektron berlawanan spin (kapasitas subkulit $2(2l+1)$).
2. **Prinsip Aufbau (aturan $n+l$ Madelung):** Subkulit cenderung diisi dari nilai $n+l$ terkecil; jika sama, nilai $n$ terkecil diisi terlebih dahulu (1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, ...).
3. **Aturan Hund:** Pada orbital-orbital degenerat, elektron mengisi orbital satu per satu dengan spin sejajar sebelum berpasangan.

**Catatan Pengecualian Logam Transisi:** Aturan $n+l$ hanyalah pedoman pengisian unsur golongan utama. Mulai dari skandium ($Z=21$), energi subkulit 3d turun di bawah 4s. Atom netral bebas seperti Cr ($[\mathrm{Ar}]\,3\mathrm{d}^5 4\mathrm{s}^1$) dan Cu ($[\mathrm{Ar}]\,3\mathrm{d}^{10} 4\mathrm{s}^1$) menyimpang dari urutan Aufbau sederhana akibat keseimbangan tolakan Coulomb dan energi pertukaran, dan saat membentuk kation, elektron 4s dilepaskan sebelum 3d.

## 6. Keterbatasan Model Atom Klasik dan Semi-Klasik

- **Dalton:** Tidak menjelaskan partikel subatomik bermuatan maupun keberadaan isotop.
- **Thomson:** Gagal menjelaskan hamburan balik partikel alfa bersudut besar pada percobaan lempeng emas.
- **Rutherford:** Berhasil menemukan inti atom padat, tetapi menurut elektrodinamika klasik, elektron yang mengorbit harus terus memancarkan energi dan runtuh ke inti.
- **Bohr:** Berhasil menurunkan tingkat energi diskret atom satu-elektron (hidrogenik):

$$E_n = -\frac{Z^2 R_{\infty} h c}{n^2} \approx -\frac{Z^2 (13.605\,693\,123\,\mathrm{eV})}{n^2}$$

Namun model Bohr gagal pada semua atom berelektron banyak (bahkan helium), memberikan momentum sudut keadaan dasar yang keliru, tidak menjelaskan arah ikatan kimia, dan bertentangan dengan prinsip ketidakpastian Heisenberg.

## 7. Miskonsepsi Umum dan Batas Asumsi

1. **Menyamakan nomor massa ($A$) dengan massa atom relatif ($A_{\mathrm{r}}$):** $A$ selalu bilangan bulat untuk satu nuklida, sedangkan $A_{\mathrm{r}}$ umumnya bilangan desimal tak berdimensi hasil rata-rata tertimbang isotop.
2. **Menulis satuan pada $A_{\mathrm{r}}$:** Menurut IUPAC, $A_{\mathrm{r}}$ tidak bersatuan (`1`), berbeda dari massa atom $m_{\mathrm{a}}$ (`u`, `kg`) dan massa molar $M$ (`g mol⁻¹`, `kg mol⁻¹`).
3. **Membayangkan orbital seperti lintasan planet:** Orbital adalah distribusi kerapatan peluang tiga dimensi.
4. **Mengira energi 4s selalu lebih rendah daripada 3d:** Pada logam transisi deret pertama, 3d lebih rendah daripada 4s dan elektron 4s dilepaskan terlebih dahulu saat ionisasi.

**Asumsi dan Batasan:** Model pengantar ini mengasumsikan atom dan nuklida terisolasi pada keadaan dasar elektronik dan inti dalam rezim kimia non-relativistik (tanpa transmutasi nuklir), serta mengabaikan kopling spin-orbit, koreksi massa inti terhingga, dan efek elektrodinamika kuantum.

# Tabel Periodik dan Kecenderungan Periodik (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.fundamentals.periodic-trends`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `chemistry.fundamentals.atomic-structure`

## 1. Struktur Tabel Periodik Unsur

Tabel periodik modern menyusun ke-118 unsur kimia berdasarkan kenaikan **nomor atom ($Z$)** sehingga pola konfigurasi elektron valensi berulang secara berkala:
- **Periode (baris 1–7):** Menunjukkan kulit utama tertinggi ($n$) yang terisi elektron pada atom netral keadaan dasar.
- **Golongan (kolom 1–18):** Penomoran resmi IUPAC memakai angka Arab 1 sampai 18 untuk menghilangkan kerancuan sistem lama angka Romawi A/B. Unsur segolongan umumnya memiliki jumlah elektron valensi serupa sehingga sifat kimianya mirip.
- **Blok (s, p, d, f):** Pengelompokan berdasarkan subkulit terakhir yang terisi: blok s (Golongan 1–2 dan He), blok p (Golongan 13–18 kecuali He), blok d (Golongan 3–12, logam transisi), dan blok f (lantanida Z = 57–71 dan aktinida Z = 89–103).

## 2. Penjelasan Fisik: Muatan Inti Efektif dan Efek Perisai

Elektron terluar (valensi) tidak merasakan seluruh muatan positif inti (+Z) karena sebagian tarikan inti terhalang oleh tolakan elektron-elektron lain (**efek perisai** atau *shielding*). Tarikan bersih yang dirasakan elektron valensi dinyatakan sebagai **muatan inti efektif**:

$$Z_{\mathrm{eff}} = Z - \sigma$$

dengan $\sigma$ adalah tetapan perisai. Melalui **aturan Slater (1930)**, elektron pada kelompok kulit yang sama hanya saling melindungi sebagian ($\sigma = 0,35$ per elektron; 0,30 untuk 1s), sedangkan elektron kulit dalam ($n-1$ dan $n-2$) melindungi jauh lebih kuat (0,85 dan 1,00). Akibatnya, dari kiri ke kanan dalam satu periode, $Z_{\mathrm{eff}}$ meningkat tajam karena $Z$ bertambah +1 sementara perisai elektron sekulit bertambah kurang dari 1.

## 3. Jari-Jari Atom dan Jari-Jari Ion

Karena awan elektron tidak memiliki tepi kaku, jari-jari atom didefinisikan secara operasional: **jari-jari kovalen** (setengah jarak ikatan kovalen tunggal), **jari-jari logam** (pada kisi kristal logam), dan **jari-jari van der Waals** (setengah jarak kontak terdekat atom tak berikatan).

- **Dalam satu periode (kiri → kanan):** Jari-jari atom cenderung **mengecil** karena $Z_{\mathrm{eff}}$ meningkat pada kulit $n$ yang sama sehingga elektron ditarik lebih dekat ke inti.
- **Dalam satu golongan (atas → bawah):** Jari-jari atom **membesar** karena bertambahnya kulit utama ($n$).
- **Jari-jari ion:** **Kation** lebih kecil daripada atom netralnya (elektron terluar lepas dan tolakan berkurang), sedangkan **anion** lebih besar daripada atom netralnya (tolakan antar-elektron meningkat). Pada **deret isoelektronik** (misalnya 10 elektron: O²⁻ > F⁻ > Ne > Na⁺ > Mg²⁺ > Al³⁺), jari-jari mengecil teratur seiring kenaikan nomor atom $Z$.

## 4. Energi Ionisasi, Afinitas Elektron, dan Keelektronegatifan

- **Energi Ionisasi Pertama ($I_1$):** Energi minimum untuk melepaskan satu elektron terluar dari atom gas netral terisolasi:

$$I_1 = E(\mathrm{X}^+(g)) - E(\mathrm{X}(g)) > 0$$

Energi ionisasi umumnya meningkat ke kanan dalam satu periode dan menurun ke bawah dalam satu golongan; pelepasan elektron kulit inti selalu menimbulkan lonjakan tajam.
- **Afinitas Elektron ($E_{\mathrm{ea}}$):** Menurut konvensi IUPAC:

$$E_{\mathrm{ea}} = E(\mathrm{X}(g)) - E(\mathrm{X}^-(g))$$

Nilai **positif** berarti penangkapan elektron melepaskan energi dan menghasilkan anion stabil (hati-hati: sebagian buku ajar memakai entalpi penangkapan elektron $\Delta_{\mathrm{eg}}H^\circ \approx -E_{\mathrm{ea}}$ yang bertanda negatif).
- **Keelektronegatifan ($\chi$):** Kecenderungan relatif suatu atom dalam ikatan kimia untuk menarik kerapatan elektron. Besaran ini bergantung skala, misalnya **skala Pauling** (F = 4,0 tertinggi, Fr ≈ 0,7 terendah) dan **skala spektroskopi Allen**:

$$\chi_{\mathrm{spec}} = k\,\frac{n_s \varepsilon_s + n_p \varepsilon_p}{n_s + n_p}$$

**Contoh Hipotetis Skala Allen:** Untuk atom golongan utama hipotetis dengan $n_s = 2$ ($\varepsilon_s = 20,0\text{ eV}$), $n_p = 4$ ($\varepsilon_p = 12,0\text{ eV}$), dan $k = 0,169\text{ eV}^{-1}$, energi konfigurasinya adalah $CE = (40,0 + 48,0)/6 = 44/3 \approx 14,6667\text{ eV}$, menghasilkan $\chi_{\mathrm{spec}} \approx 2,4787$.

## 5. Pengecualian Utama dan Alasan Fisiknya

1. **Penurunan $I_1$ dari Be ke B:** Data NIST ASD menunjukkan $I_1(\mathrm{Be}) = 9,3227\text{ eV}$ (899,50 kJ mol⁻¹) turun menjadi $I_1(\mathrm{B}) = 8,2980\text{ eV}$ (800,64 kJ mol⁻¹). Elektron terluar boron berada di subkulit 2p yang berenergi lebih tinggi dan lebih terlindungi oleh subkulit 2s² yang terisi penuh.
2. **Penurunan $I_1$ dari N ke O:** $I_1(\mathrm{N}) = 14,5341\text{ eV}$ (1402,33 kJ mol⁻¹) turun menjadi $I_1(\mathrm{O}) = 13,6181\text{ eV}$ (1313,95 kJ mol⁻¹). Pada oksigen (2p⁴), elektron keempat harus berpasangan dalam satu orbital 2p sehingga timbul tambahan tolakan elektrostatik antar-elektron.
3. **Afinitas Elektron F Lebih Kecil daripada Cl:** $E_{\mathrm{ea}}(\mathrm{F}) = 3,401\,19\text{ eV}$ (328,16 kJ mol⁻¹) lebih kecil daripada $E_{\mathrm{ea}}(\mathrm{Cl}) = 3,612\,73\text{ eV}$ (348,58 kJ mol⁻¹) karena subkulit 2p fluor sangat sempit sehingga elektron tambahan mengalami tolakan kuat.
4. **Afinitas Elektron Negatif / Tak Terikat:** Be (2s²), N (2p³), dan Ne (2p⁶) tidak membentuk anion gas stabil karena subkulit penuh atau setengah penuh menolak elektron tambahan.
5. **Kontraksi Lantanida (4f):** Orbital 4f memiliki efek perisai lemah, sehingga pertambahan 14 proton pada lantanida menyusutkan jari-jari unsur periode 6 setelahnya (seperti Hf mendekati Zr).

## 6. Miskonsepsi Umum, Asumsi, dan Keterbatasan

1. **Menganggap tren periodik selalu mulus tanpa pengecualian:** Pengecualian Be/B, N/O, dan F/Cl merupakan konsekuensi fisik langsung dari struktur subkulit kuantum dan tolakan pasangan elektron.
2. **Salah membaca tanda afinitas elektron:** Selalu periksa apakah tabel menggunakan definisi IUPAC ($E_{\mathrm{ea}} > 0$ eksotermik) atau entalpi penangkapan elektron ($\Delta_{\mathrm{eg}}H^\circ < 0$ eksotermik).
3. **Asumsi dan Keterbatasan Model:** Tren $I_1$ dan $E_{\mathrm{ea}}$ berlaku bagi atom gas terisolasi keadaan dasar; aturan Slater mengabaikan pemisahan energi ns/np dan tolakan pasangan elektron sehingga tidak dapat memprediksi penurunan $I_1$ pada Be/B atau N/O.

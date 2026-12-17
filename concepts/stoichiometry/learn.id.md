# Stoikiometri dan Rasio Mol (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.quantitative.stoichiometry`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `chemistry.fundamentals.formulas-equations`, `physics.measurement.si-units`, `math.algebra.linear-equations`

## 1. Jumlah Zat, Mol, dan Tetapan Avogadro

**Jumlah zat** ($n$, satuan dasar SI **mol**) mengukur banyaknya **entitas elementer** tertentu (atom, molekul, ion, elektron, atau satuan rumus) yang wajib disebutkan secara eksplisit. Berdasarkan revisi SI 2019 dari BIPM, satu mol berisi tepat 6,022 140 76 × 10²³ entitas elementer, sehingga **tetapan Avogadro** bernilai eksak:

$$N_{\mathrm{A}} = 6.022\,140\,76 \times 10^{23}\,\mathrm{mol}^{-1}, \qquad n = \frac{N}{N_{\mathrm{A}}}$$

## 2. Massa Molar dan Hubungan Partikel–Mol–Massa

**Massa molar** ($M_B$, satuan SI kg mol⁻¹, lazim g mol⁻¹) menghubungkan massa dan jumlah zat:

$$M_B = \frac{m_B}{n_B} = A_{\mathrm{r}}(B)\,M_{\mathrm{u}}$$

Pasca-revisi SI 2019, karena $N_{\mathrm{A}}$ ditetapkan eksak sementara $m_{\mathrm{u}} = m_{\mathrm{a}}(^{12}\mathrm{C})/12$ tetap mengacu pada karbon-12, tetapan massa molar $M_{\mathrm{u}} = N_{\mathrm{A}} m_{\mathrm{u}} = 1,000\,000\,001\,05(31) \times 10^{-3}\text{ kg mol}^{-1}$ tidak lagi eksak 1 g mol⁻¹, namun selisih relatifnya (~1,05 × 10⁻⁹) diabaikan dalam perhitungan pengantar. Analisis dimensi (*quantity calculus*) menjaga kekonsistenan satuan di sepanjang hubungan $N / N_{\mathrm{A}} = n = m / M$.

**Contoh Fiktif 1:** Zat fiktif Z bermassa molar 50,0 g mol⁻¹ dengan massa sampel 125,0 g memiliki:

$$n_{\mathrm{Z}} = \frac{125.0\,\mathrm{g}}{50.0\,\mathrm{g\,mol}^{-1}} = 2.50\,\mathrm{mol}, \qquad N_{\mathrm{Z}} = (2.50\,\mathrm{mol})(6.022\,140\,76 \times 10^{23}\,\mathrm{mol}^{-1}) = 1.505\,535\,19 \times 10^{24}\,\text{entitas}$$

## 3. Rasio Mol Simbolik, Kemajuan Reaksi, dan Pereaksi Pembatas

Dengan bilangan stoikiometri bertanda $\nu_i$ (negatif bagi pereaksi, positif bagi produk) dan **kemajuan reaksi** $\xi$ (satuan mol), perubahan jumlah zat setiap spesies mengikuti persamaan linear:

$$n_i = n_{i,0} + \nu_i\,\xi, \qquad \xi_{\max} = \min_{i \in \mathrm{pereaksi}}\left(\frac{n_{i,0}}{|\nu_i|}\right)$$

**Contoh Model Konservasi Fiktif:** Tinjau $2\,\mathrm{A} + 3\,\mathrm{B} \to \mathrm{C} + 2\,\mathrm{D}$ dengan massa molar konsisten-massa $M_{\mathrm{A}} = 20,0$, $M_{\mathrm{B}} = 30,0$, $M_{\mathrm{C}} = 50,0$, dan $M_{\mathrm{D}} = 40,0\text{ g mol}^{-1}$ (2(20)+3(30) = 130 = 1(50)+2(40)). Dari kondisi awal 5,0 mol A dan 6,0 mol B:
1. $\xi_{\max} = \min(5,0/2,\, 6,0/3) = 2,0\text{ mol}$, sehingga B adalah **pereaksi pembatas**.
2. Jumlah mol akhir: 1,0 mol A, 0,0 mol B, 2,0 mol C, dan 4,0 mol D.
3. Pemeriksaan kekekalan massa: massa awal 280,0 g sama persis dengan massa akhir 280,0 g (sisa selisih 0,0 g).

## 4. Asumsi, Miskonsepsi, dan Keterbatasan

- **Asumsi:** Entitas elementer harus disebutkan jelas; model mengasumsikan sistem tertutup, zat murni, satu jalur reaksi tunggal, dan konversi tuntas 100% ($\xi = \xi_{\max}$) tanpa kesetimbangan termodinamika atau reaksi samping.
- **Miskonsepsi Umum:** Menerapkan koefisien reaksi langsung pada massa (gram) alih-alih mol, atau menentukan pereaksi pembatas semata-mata dari angka mol terkecil tanpa membaginya dengan $|\nu_i|$.

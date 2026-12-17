# Konsentrasi Larutan (Catatan Pembelajaran Bahasa Indonesia)

- **ID Konsep:** `chemistry.quantitative.solution-concentration`
- **Versi Sumber Inggris:** `0.1.0`
- **Tingkat Validasi:** `L0` (Draf Riset Awal)
- **Prasyarat:** `chemistry.quantitative.stoichiometry`, `math.functions.linear-functions`

## 1. Zat Terlarut, Pelarut, dan Larutan

**Larutan** adalah campuran homogen satu fasa yang komposisinya seragam hingga skala molekuler atau ionik. Komponen utama disebut **pelarut** (solven, indeks A), sedangkan komponen terdispersi disebut **zat terlarut** (solut, indeks B). Seluruh pembahasan di sini bersifat matematis-konseptual tanpa prosedur pembuatan larutan di laboratorium.

## 2. Empat Ukuran Konsentrasi Utama

1. **Konsentrasi Molar / Kemolaran ($c_B$):** Jumlah mol zat terlarut dibagi **volume total larutan** ($c_B = n_B / V$, satuan SI mol m⁻³, lazim mol L⁻¹; 1 mol L⁻¹ = 1000 mol m⁻³). Nilainya **bergantung suhu** karena volume cairan berubah terhadap suhu.
2. **Kemolalan / Molalitas ($b_B$):** Jumlah mol zat terlarut dibagi **massa pelarut murni** ($b_B = n_B / m_A$, satuan SI mol kg⁻¹)—*bukan* massa total larutan. Nilainya **tidak bergantung suhu**.
3. **Fraksi Massa ($w_B$):** Perbandingan massa komponen terhadap massa total larutan ($w_B = m_B / \sum_i m_i$, tak berdimensi pada [0, 1], $\sum_i w_i = 1$).
4. **Fraksi Mol ($x_B$):** Perbandingan jumlah mol komponen terhadap jumlah mol total larutan ($x_B = n_B / \sum_i n_i$, tak berdimensi pada [0, 1], $\sum_i x_i = 1$).

## 3. Hubungan Konversi Antar-Satuan Konsentrasi

Untuk larutan biner hipotetis dengan rapat massa larutan $\rho = (m_A + m_B)/V$ pada suhu dan tekanan tetap (tanpa mengasumsikan volume bersifat aditif):

$$b_B = \frac{c_B}{\rho - c_B M_B}, \qquad c_B = \frac{\rho\, b_B}{1 + b_B M_B}, \qquad w_B = \frac{c_B M_B}{\rho} = \frac{b_B M_B}{1 + b_B M_B}$$

$$b_B = \frac{w_B}{(1 - w_B) M_B}, \qquad x_B = \frac{b_B M_A}{1 + b_B M_A}, \qquad x_B = \frac{w_B / M_B}{w_B / M_B + (1 - w_B)/M_A}$$

Konversi antarbesaran berbasis massa ($b_B, w_B, x_B$) hanya memerlukan massa molar, sedangkan konversi yang melibatkan kemolaran ($c_B$) mutlak memerlukan rapat massa larutan $\rho$.

## 4. Contoh Matematis Hipotetis

Misalkan model larutan biner hipotetis berisi 1,5 mol Zat Terlarut S (massa molar 60,0 g mol⁻¹, massa 90,0 g) dan 25,0 mol Pelarut A (massa molar 18,0 g mol⁻¹, massa 450,0 g = 0,450 kg), dengan rapat massa larutan 1,08 g mL⁻¹ (1080 kg m⁻³):
1. Massa total 540,0 g, sehingga volume total $V = 540,0 / 1,08 = 500,0\text{ mL} = 0,500\text{ L}$.
2. Kemolaran $c_{\mathrm{S}} = 1,5 / 0,500 = 3,00\text{ mol L}^{-1} = 3000\text{ mol m}^{-3}$.
3. Kemolalan $b_{\mathrm{S}} = 1,5 / 0,450 = 10/3 \approx 3,3333\text{ mol kg}^{-1}$.
4. Fraksi massa $w_{\mathrm{S}} = 90,0 / 540,0 = 1/6 \approx 0,1667$ ($w_{\mathrm{A}} = 5/6$); fraksi mol $x_{\mathrm{S}} = 1,5 / 26,5 = 3/53 \approx 0,05660$ ($x_{\mathrm{A}} = 50/53$).
5. Verifikasi silang: $b_{\mathrm{S}} = 3,00 / (1,08 - 3,00 \times 0,060) = 3,00 / 0,90 = 10/3\text{ mol kg}^{-1}$ (cocok eksak).

## 5. Asumsi, Keterbatasan, dan Miskonsepsi

- **Asumsi dan Batasan:** Sistem biner satu fasa dengan zat terlarut non-reaktif dan tidak terdisosiasi; massa selalu kekal ($m_{\mathrm{tot}} = m_A + m_B$), tetapi volume campuran umumnya tidak aditif; pada larutan pekat non-ideal, sifat termodinamika bergantung pada aktivitas ($a_B = \gamma_B b_B / b^\circ$).
- **Miskonsepsi Umum:** Membagi mol zat terlarut dengan massa *total larutan* (bukan massa pelarut) saat menghitung kemolalan, atau menyamakan 1 mol L⁻¹ dengan 1 mol kg⁻¹.

# 2. SOW, Production Cost (PC) & Selling Price Form (SF)

Tiga dokumen ini menjawab tiga pertanyaan secara berurutan:
- **SOW**: apa yang dikerjakan?
- **PC**: berapa biayanya?
- **SF**: berapa harga jualnya?

Ketiganya dibuat berurutan dari Radar yang sudah masuk stage (tahap dokumen) Inquiry.

```
Radar Inquiry ─(otomatis)─► SOW ─Generate PC─► PC ─Create SF─► SF ─Send To Quotation─► Radar Quotation
```

---

## 2.1 Scope of Work (SOW)

**Pelaku:** Engineer, Engineer Manager, PPIC SPV, B&P Manager, Pricing & Sales Estimator SPV (PSES SPV).
**Hak akses SOW ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Engineer **C**; Engineer Manager dan B&P Manager **A**; PPIC SPV dan Pricing & Sales Estimator SPV **A & E** (menyetujui sekaligus melengkapi isi); Sales Engineer, Manager Sales, Estimator, Sales Support SPV, dan Direksi **R**.
**Menu:** aplikasi **Project › Scope Of Work (SOW)**.

![Daftar SOW](images/02-sow-pc-sf/01-sow-list.png)

SOW dibuat otomatis saat Sales klik **Send To Inquiry** di Radar. Data Radar ikut tersalin: customer, deskripsi, durasi, prioritas, metode, dan kategori.

### Stage & tanggung jawab

| Stage | Dikerjakan oleh | Aktivitas |
|---|---|---|
| Draft | Engineer Manager | Pilih engineer di **Assigned To**, lalu Confirm |
| Engineering SPV | Engineer yang ditugaskan (Engineering / Material / Inspection) | Susun daftar pekerjaan di tab Labour (Import Excel atau Add Task), isi Material dan Equipment, lalu Confirm |
| Engineer Manager | Engineer Manager | Review |
| PPIC SPV | PPIC SPV | Isi **Unit, Man Power, Shifts, Day, Hours** per task. Isi juga Material, Equipment, dan Overhead |
| B&P Manager | B&P Manager | Review |
| Pricing & Sales Estimator SPV | Pricing & Sales Estimator SPV (Sales Support) | Review akhir |
| Done | – | Tombol **Generate PC** tersedia |
| Correction / Cancel | – | Perbaikan / batal |

> Urutan ini mengikuti konfigurasi stage SOW yang berlaku sejak 16-12-2026 (sama di server dev dan lokal). Sebelumnya stage Draft dikerjakan engineer dan stage Engineering SPV hanya bisa di-Confirm admin.

### Langkah di Draft (Engineer Manager)

1. Isi **Assigned To** dengan engineer yang akan menyusun SOW. Pilihannya hanya user dengan Assignment Type SOW atau Both.
2. Klik **CONFIRM**. SOW pindah ke stage **Engineering SPV**.

### Langkah di Engineering SPV (Engineer)

1. Buka tab **Labour**. Klik **IMPORT EXCEL** untuk meng-upload daftar task. Cara lain: **ADD TASK** (tambah manual), **EXPORT EXCEL** (unduh), atau **CLEAR TASK** (hapus semua task).

   Format file Excel untuk Import:
   - Sel B1 berisi `PROJECT TASK MASTER LIST`.
   - Data mulai di baris 5.
   - Kolom B = Description, kolom C = Type Labour (Workshop/Onsite), kolom D = Level (2 = grup, 3 = sub-task).
2. Isi tab **Material** dan **Equipment** bila sudah diketahui.
3. Klik **CONFIRM**.

![Contoh SOW dengan Labour Task hasil import](images/02-sow-pc-sf/02-sow-form-draft.png)

### Di PPIC SPV: mengisi jam kerja

Isi Unit, Man Power, Shifts, Day, dan Hours untuk setiap sub-task. **Total Hours** dihitung otomatis:
- **Workshop**: Man Power × Shifts × Day × Hours.
- **Onsite**: Man Power × Day. Shifts dan Hours tidak dipakai.

![SOW tahap PPIC SPV](images/02-sow-pc-sf/03-sow-form-ppic.png)

Isi tab **Material** dengan kebutuhan bahan. Isi tab **Overhead** dengan biaya overhead. Baris overhead mengikuti Template Sales yang disiapkan admin.

![SOW tab Material](images/02-sow-pc-sf/04-sow-tab-material.png)
![SOW tab Overhead](images/02-sow-pc-sf/05-sow-tab-overhead.png)

### SOW Done → Generate PC

Setelah semua approval selesai, SOW menjadi **Done**. Lalu Pricing & Sales Estimator SPV membuat PC:

1. Klik **GENERATE PC**.
2. Pilih **Assigned To**, yaitu estimator dengan Assignment Type PC atau Both.
3. Klik **GENERATE**. Muncul pesan *"PC document with no … has been created"*.

Setelah PC terbentuk, tombol **GENERATE PC** hilang. Sebagai gantinya muncul smart button **PC** di kanan atas.

![SOW Done](images/02-sow-pc-sf/06-sow-done.png)
![Wizard Create PC Document](images/02-sow-pc-sf/07-wizard-generate-pc.png)

Tombol lain di stage Done: **REVISION** (membuat revisi SOW).

---

## 2.2 Production Cost (PC)

**Pelaku:** Estimator, Pricing & Sales Estimator SPV, Sales Engineer, Manager Sales, dan Direksi (sesuai nilai).
**Hak akses PC ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Estimator dan Pricing & Sales Estimator SPV **C**; Manager Sales, T&E Director, dan President Director **A**; Sales Engineer, Director S&M, dan Sales Support SPV **R**. Catatan: alur di sistem saat ini tetap punya stage **Sales Engineer**. Stage ini harus di-Confirm oleh Sales Engineer.
**Menu:** **Sales › Production Cost (PC)**. PC tidak bisa dibuat manual dari daftar. PC selalu berasal dari SOW.

![Daftar PC](images/02-sow-pc-sf/08-pc-list.png)

### Mengisi biaya (hanya di Draft)

| Tab | Isi |
|---|---|
| **Labour** | Daftar task (**Labour Task**) dari SOW. Isi **Shop Rate** per task. Shop Cost dihitung dari Total Hours, **hanya untuk task Workshop**. Biaya tenaga **Onsite** diisi di tabel **Man Power** (Shop Rate × Total Days). Safety Factor diisi dalam persen |
| **Material** | Ada dua tabel: **Material Local** dan **Material Import**. Keduanya bisa Import/Export Excel. Lihat penjelasan di bawah tabel ini |
| **Equipment** | Sewa alat (Unit Cost, Day/Lot, Safety Factor) |
| **Subcontractor** | Pekerjaan subkontraktor |
| **Overhead** | Overhead Summary Worksheet. Kalau ada Material Import, baris **Customs Clearance** dibuat otomatis (Bea Masuk 5% + PPN 11% + PPh 22 7,5%) |
| **Miscellaneous** | Cost of Finance (Percent, Month) |

**Mengisi Material Local:**
- Baris tanpa rumus berat: isi **Unit Cost** dengan harga per unit.
- Baris dengan Material + Type + dimensi (berat dihitung otomatis): isi **Unit Cost** dengan **harga per kg**. Alasannya, Total Cost = Unit Cost × Qty × berat × (1 + Safety Factor %).

**Mengisi Material Import:** isi blok **Komponen Biaya LC**, yaitu Currency, **GET RATE** (ambil kurs hari ini), Discount, Delivery Time, Hedging Kurs, Biaya Penerbitan, dan Biaya Akseptasi.

![PC Draft – tab Labour](images/02-sow-pc-sf/09-pc-form-draft-labour.png)
![PC – tab Material (Local, Import, Komponen Biaya LC)](images/02-sow-pc-sf/10-pc-tab-material.png)
![PC – tab Overhead](images/02-sow-pc-sf/11-pc-tab-overhead.png)
![PC – tab Equipment](images/02-sow-pc-sf/11b-pc-tab-equipment.png)

Bagian bawah form menampilkan **Total Summary Worksheet**: Total Labour, Material, Equipment, Subcontractor, Overhead, Miscellaneous, dan **Total COGS** (total biaya produksi).

![Total Summary Worksheet](images/02-sow-pc-sf/12-pc-total-summary.png)

### Approval bertingkat berdasarkan Total COGS

```
Draft → SPV Pricing & Sales Estimator → Sales Engineer → Manager Sales → T&E Director → F&A Director → President Director → Done
```

Setiap approver punya batas nilai. Kalau Total COGS masih dalam batas approver tersebut, PC langsung menjadi **Done** setelah dia klik Confirm.

| Approver | Batas Total COGS | Jika COGS masuk batas |
|---|---|---|
| Manager Sales | 0 – 249.999.999 | Langsung **Done** |
| T&E Director | 250 juta – 499.999.999 | Langsung **Done** |
| F&A Director | 500 juta – 999.999.999 | Langsung **Done** |
| President Director | ≥ 1 miliar | **Done** |

Contoh demo: COGS Rp 425,6 juta. Alurnya menjadi Draft → SPV → Sales Engineer → Manager Sales → **T&E Director** → Done. Stage approver (Manager Sales sampai President Director) hanya tampil di statusbar saat dokumen sedang berada di stage tersebut.

![PC di stage T&E Director](images/02-sow-pc-sf/12b-pc-stage-te-director.png)

**Pesan yang bisa muncul saat Confirm dari Draft (kalau ada Material Import):**
- *"Rate harap di update. Please choose the Currency and click Get Rate."* Pilih Currency, lalu klik **GET RATE**.
- *"There is no … rate for today yet…"* Kurs hari ini belum diinput di sistem. Minta Finance mengisi kurs.
- *"Kurs is not today's … rate. Please click Get Rate before confirming."* Klik **GET RATE** lagi sebelum Confirm.

**Tombol lain:**
- **Correction**: isi alasan (Remarks, wajib) di jendela *Reason for cancellation*, lalu klik **CONFIRM**. Alasan tercatat di chatter dan PC pindah ke stage Correction.
- **Reset To Draft**: tersedia di stage Correction.
- **Revision**: tersedia di stage Done/Cancel. Tombol ini membuat salinan `…/REV.n` lengkap dengan semua baris biaya, termasuk Material Import dan Unit Cost material. Anda tidak perlu mengisi ulang.

### PC Done → Create SF / Send To Quotation

| Type Radar | Tombol di PC Done | Hasil |
|---|---|---|
| Normal (Inquiry Req = SF) | **CREATE SF** | SF Draft dibuat |
| Internal / Warranty (Inquiry Req = PC) | **Send To Quotation** | Radar langsung pindah ke Quotation |

![PC Done dengan tombol Create SF](images/02-sow-pc-sf/13-pc-done.png)

Setelah SF dibuat, tombol **CREATE SF** hilang dan muncul smart button **SF**.

---

## 2.3 Selling Price Form (SF)

**Pelaku:** Sales Engineer, Manager Sales, Director Sales & Marketing, President Director.
**Hak akses SF ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **C**; Manager Sales, Director Sales & Marketing, dan President Director **A**; Sales Support SPV **R**.
**Menu:** **Radar › Radar › Selling Price Form (SF)**.

### Menetapkan harga jual dengan Set Goal

SF dibuat dari PC. Total COGS dari PC ikut tersalin. Sebelum menghitung harga, pilih dulu **Include PPN** (Yes/No); tanpa pilihan ini SF tidak bisa disimpan. Ada dua cara menetapkan harga jual:
- **Cara 1:** isi **Mark Up (%)** secara manual.
- **Cara 2:** isi target **Final Total Selling**, yaitu angka bulat yang ingin ditawarkan. Lalu:
  1. Klik **SET GOAL**.
  2. Jawab konfirmasi *"Are you sure you want to recalculate using Goal Seek and update the values?"*.
  3. Sistem menghitung Mark Up secara otomatis dan menampilkan *"Goal Seek completed successfully…"*.

Mark Up, Set Goal, dan Calculate hanya bisa dipakai di stage Draft.

![SF sebelum Set Goal](images/02-sow-pc-sf/14-sf-draft-before-goal.png)
![SF hasil Set Goal (masih Draft) – Final Total Selling Rp 850 juta, margin 49,93% (Rp 424,4 juta)](images/02-sow-pc-sf/15-sf-after-goal-seek.png)

Tab **Marketing Summary Worksheet** berisi komponen biaya pemasaran, misalnya Sponsorship, Marketing Fee Agent, Nego, Royalty, Entertain, Jaminan, Asuransi, dan Penalty. Isi Percent atau nilainya, lalu klik **CALCULATE**.

Field **Include PPN** (Yes/No) di bagian atas menentukan apakah harga sudah termasuk PPN. Untuk customer KSO, nilainya otomatis Yes.

![Marketing Summary Worksheet](images/02-sow-pc-sf/16-sf-tab-marketing-summary.png)

### Approval SF

```
Draft → Manager Sales (≤ 499.999.999) → S&M Director (500 jt – 999.999.999) → President Director (≥ 1 M) → Done
```

SF langsung **Done** di approver yang batas nilainya sesuai, **asalkan Final Margin ≥ 30%**. Nilai yang dibandingkan adalah Total Selling Price. Untuk KSO, yang dibandingkan adalah Total Selling KSO termasuk pajak.

Kalau Final Margin < 30%, SF tidak bisa langsung Done. SF harus disetujui berurutan sampai President Director.

Contoh demo (Rp 850 jt, margin 49,93%): Draft → Manager Sales → S&M Director → Done.

PC harus sudah Done sebelum SF bisa di-Confirm. Kalau belum, muncul pesan *"Please complete the PC document process first…"*

### SF Done → Send To Quotation

1. Klik **SEND TO QUOTATION**.
2. Jawab konfirmasi *"Are you sure you want to create Quotation with this SF?"*.
3. Nomor SF/PC/SOW dan harga ditulis ke Radar. Radar pindah ke stage **Quotation**.

Setelah itu tombol **SEND TO QUOTATION** tidak tampil lagi di SF tersebut. Lanjutkan ke [Bab 1.4](01-radar.md#14-quotation--print-sph).

![SF Done](images/02-sow-pc-sf/17-sf-done.png)

Tombol lain: **Correction, Reset To Draft, Revision, Calculate**, dan **Print (SF Print Out)**.

# 10. Dashboard & Monitoring

**Menu:** aplikasi **My Dashboard** (Dashboard Radar, Dashboard WOR, Dashboard Analysis, Dashboard Production Cost) dan **Radar › Monitoring**.

Data yang Anda lihat di Dashboard Radar dan Dashboard WOR tergantung peran Anda:
- **Direksi** (Director Sales & Marketing, President Director, F&A Director, T&E Director): melihat semua data.
- **Manager Sales**: melihat data departemennya.
- **Sales Engineer**: hanya melihat data miliknya sendiri (Radar/WOR dengan Sales = dirinya).
- **Pengguna lain** melihat dashboard kosong. Contohnya user Commercial, atau user yang punya grup *Sales Radar Module / Manager* tetapi tidak punya grup *Sales SF Module / Manager*.

Engineering, PPIC, B&P, Estimator, dan Sales Support punya akses baca Radar/WOR di [matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses). Tetapi dashboard mereka tetap kosong. Gunakan menu daftar Radar/WOR.

> **Perhatian Manager Sales.** Saat ini Dashboard Radar dan Dashboard WOR menampilkan error *"column u.department_id does not exist"* / *"column r.department_id does not exist"* untuk Manager Sales (user dengan grup *Sales SF Module / Manager* tanpa grup Direksi). Ini masalah sistem, bukan kesalahan Anda. Sampai diperbaiki, pakai menu daftar Radar/WOR dengan filter Sales. Detail untuk tim IT ada di [Lampiran 2](lampiran-catatan-temuan.md#akses-user-vs-matriks-akess-all-userxlsx).

Aturan di atas hanya berlaku untuk Dashboard Radar dan Dashboard WOR. Dashboard Analysis dan Dashboard Production Cost menampilkan semua data untuk semua peran. Customer Survey Dashboard dijelaskan di [Bab 14](14-customer-survey.md#144-customer-survey-dashboard).

## Dashboard Radar

Pilih periode dengan tombol **Day / Week / Month / Year / Custom**. Pilihan awalnya **Year**. Periode dihitung dari tanggal Radar dibuat. Dashboard ini berisi tiga tabel:
- **Radar Summaries by Sales**: jumlah Radar per stage per Sales, ditambah Total Value.
- **Radar Summaries by Month**: jumlah Radar per bulan.
- **Radar Summaries Sales vs Month**: tabel berwarna (heatmap) per Sales per bulan.

Klik angka untuk membuka daftar Radar di balik angka itu.

![Dashboard Radar](images/10-dashboard/01-dashboard-radar.png)

## Dashboard WOR

Pilihan periodenya sama dengan Dashboard Radar. Periode dihitung dari tanggal WOR dibuat. Dashboard ini berisi empat tabel:
- **WOR Summary by Sales**: jumlah WOR per Sales per kategori dan status (Not Start = No Start, In Progress, Finished, Completed, Hold, Closed), ditambah Value.
- **WOR Summaries by Month**: rincian yang sama per bulan.
- **WOR Summaries Sales vs Month**: jumlah WOR per Sales per bulan.
- **Revenue Invoice**: nilai invoice customer per Sales per bulan, berdasarkan Invoice Date.

WOR yang belum punya Sales dikelompokkan di baris **No Sales**. Baris **Grand Total** di bagian bawah adalah total seluruh WOR. Klik angka untuk membuka daftar WOR atau invoice terkait. Panduan lengkap memantau WOR per bulan per Sales Engineer ada di [Bab 13](13-monitoring-wor-sales.md).

![Dashboard WOR](images/10-dashboard/02-dashboard-wor.png)

## Dashboard Analysis

Dashboard ini berisi:
- rekap tender (Total Count, Total Value, Win, Pra Qualification, Tender Evaluation, No Quote),
- status semua tender,
- peta lokasi customer,
- Win vs Lost (jumlah dan nilai, dari Radar Resume),
- top equipment,
- daftar Win/Lost/Tender Evaluation/No Quote.

Hal yang perlu diketahui:
- Rekap, grafik, dan top equipment hanya menghitung Radar dengan Method **Tender**. Karena itu angkanya bisa jauh lebih kecil dari Dashboard Radar.
- Dashboard ini tidak punya filter periode. Semua data ditampilkan.
- Peta kosong kalau customer belum punya koordinat lokasi (latitude/longitude).
- Grafik Win vs Lost kosong kalau belum ada Radar Resume untuk Radar Tender.

![Dashboard Analysis](images/10-dashboard/03-dashboard-analysis.png)

## Dashboard Production Cost

**My Dashboard › Dashboard Production Cost.** Dashboard ini merekap nilai COGS (biaya produksi) dari dokumen Production Cost (PC). Pakai dashboard ini untuk melihat berapa banyak estimasi biaya yang dibuat, berapa total nilainya, dan untuk job apa.

**Filter** di bagian atas berlaku untuk semua kartu dan tabel:

| Filter | Isi |
|---|---|
| Sales | *All Sales* atau satu Sales. Daftar ini hanya berisi karyawan departemen Direktorat **S & M** dengan unit **MKT1**, **MKT2**, atau **OEM** (data HR). Sales lain tidak bisa dipilih, termasuk user yang bukan karyawan di unit tersebut |
| Month | Bulan berdasarkan **Date** PC |
| Year | 5 tahun terakhir, berdasarkan **Date** PC |
| Reset | Kembali ke semua data |

Isi dashboard:

| Bagian | Isi |
|---|---|
| **Recapitulation** | *COGS Quantity* (jumlah PC) dan *COGS Total Value* (jumlah Total COGS) |
| **COGS Value By Month** | Grafik garis Total COGS per bulan (Januari–Desember). Kalau filter Month dipilih, hanya bulan itu yang terisi |
| **COGS Value Pct** | Total COGS per **stage Radar** asal PC (misalnya Inquiry, Win), dalam pie chart dan daftar nilai |
| **Job Category Pct** | Persentase PC per Category Radar (misalnya Workshop Repair) |
| **COGS Quantity Pct** | Jumlah PC per stage Radar |
| **Equipment Pct** | Persentase kategori equipment (Gas Turbine, Pump, dan lain-lain) dari Radar asal PC |
| **COGS Top Value** | Daftar PC, diurutkan dari Total COGS terbesar. Isinya PC Number, Customer, Job Description, Sales, Total COGS. Ada 10 baris per halaman; klik tombol panah untuk pindah halaman |

![Dashboard Production Cost (filter Month = December)](images/10-dashboard/05-dashboard-production-cost.png)

**Klik untuk melihat detail:**
- Klik potongan pie **COGS Value Pct** atau **COGS Quantity Pct**: terbuka daftar PC dengan stage Radar tersebut.
- Klik potongan **Job Category Pct**: terbuka daftar **Radar** dengan kategori tersebut (semua Radar, bukan hanya yang punya PC).
- Klik potongan **Equipment Pct**: terbuka daftar PC yang Radar-nya memuat kategori equipment tersebut.
- Klik baris **COGS Top Value**: terbuka PC tersebut.

> Daftar yang terbuka dari klik **tidak** mengikuti filter Sales/Month/Year. Karena itu isinya bisa lebih banyak dari angka di dashboard.

Cara sistem menghitung:
- Semua PC dihitung, di **semua stage** (termasuk Draft, Correction, Cancel, dan PC hasil Revision). Data tidak dibatasi peran.
- Pie chart hanya menghitung PC yang punya Radar.
- *COGS Top Value* hanya menampilkan PC yang sudah punya Customer. Karena itu jumlah barisnya bisa lebih sedikit dari *COGS Quantity*. Kolom **Sales** di tabel ini berisi user yang membuat PC, bukan Sales di Radar.
- Satu PC dengan angka yang tidak wajar bisa membuat semua grafik sulit dibaca. Di data uji, PC `0005/PC/1126` (Draft) bernilai sekitar Rp 2,2 kuadriliun. Karena itu screenshot di atas memakai filter Month = December. Temuan ini dicatat di [Lampiran 2](lampiran-catatan-temuan.md).

## Monitoring Radar SOW PC SF (Excel)

**Radar › Monitoring › Monitoring Radar SOW PC SF.**

1. Pilih periode (Date From – Date To).
2. Klik **Print to Excel (XLSX)**.

File Excel berisi satu baris per Radar (disaring berdasarkan tanggal Radar). Setiap baris memuat nomor WOR Draft, nomor dan stage SOW, PC, SF, COGS, dan margin. Laporan ini menampilkan semua Radar dan tidak dibatasi peran.

![Wizard Monitoring](images/10-dashboard/04-monitoring-wizard.png)

## Laporan lain di Sales › Reporting

Menu **Sales › Reporting** hanya tampil untuk user dengan grup **Sales / Administrator**. Ketiga laporan di menu ini dipakai dengan cara yang sama (lihat juga [Bab 13.2](13-monitoring-wor-sales.md#132-laporan-excel-wor-by-salesman)):

1. Pilih **Period** (tahun).
2. Klik **PRINT TO EXCEL (XLSX)**.
3. Klik link file di bagian *Download Report*.

Laporan ini **tidak** dibatasi peran. Semua Sales ikut tampil.

Ketiga file memakai susunan kolom yang sama:

| Kolom | Isi |
|---|---|
| No | Nomor urut |
| SALES | Nama Sales |
| INITIAL | Inisial dari data karyawan (kosong kalau belum diisi di HR) |
| AKTUAL Januari–Desember | Nilai per bulan (cara hitung di bawah) |
| TOTAL | Jumlah Januari–Desember |

Di bawahnya ada baris **TOTAL** untuk semua Sales, lalu keterangan *Dicetak Oleh* dan *Tanggal Cetak*. Daftar Sales berisi semua user yang menjadi **Sales** pada WOR dengan **Order Date** di tahun Period. Kalau tidak ada, link file tidak muncul.

### Sales By Salesman

Judul file **REPORT SALES – PERIODE &lt;tahun&gt;**. Nama file `SALES BY SALESMAN - PERIODE <tahun>_<jam>.xlsx`.

Nilai per bulan = jumlah **nilai baris invoice termasuk pajak**, dari customer invoice yang:
- berstatus **Posted** dan **belum dibayar** (*Not Paid*),
- punya **Invoice Date** di bulan tersebut,
- barisnya terhubung ke baris WOR milik Sales tersebut.

Artinya, angka ini adalah **tagihan yang sudah diterbitkan dan belum dibayar**. Invoice berikut tidak ikut dihitung: yang sudah lunas, dibayar sebagian (*Partial*), sedang diproses (*In Payment*), atau masih Draft. Karena itu angka satu bulan bisa **turun** setelah customer membayar. Baris **FEE** di bawah TOTAL selalu kosong, karena perhitungannya dinonaktifkan di sistem.

### Cash In By Salesman

Judul file **REPORT CASH IN – PERIODE &lt;tahun&gt;**. Nama file `CASH IN BY SALESMAN - PERIODE <tahun>_<jam>.xlsx`. Tidak ada baris FEE.

Nilai per bulan = jumlah **pembayaran** yang dicocokkan ke customer invoice, dengan syarat:
- invoice sudah **Paid** (lunas),
- *Source Document* invoice = nomor WOR milik Sales tersebut,
- bulan diambil dari **Invoice Date**, **bukan** tanggal pembayaran.

Contoh: pembayaran bulan Agustus untuk invoice bertanggal Juni masuk ke kolom **Juni**. Pembayaran untuk invoice yang belum lunas (dibayar sebagian) baru muncul setelah invoice itu lunas.

> Sales By Salesman (belum dibayar) dan Cash In By Salesman (sudah lunas) tidak saling melengkapi secara persis. Invoice *Partial* dan *In Payment* tidak masuk di keduanya. Temuan ini dicatat di [Lampiran 2](lampiran-catatan-temuan.md).

### WOR By Salesman

Nilai WOR per bulan per Sales, berdasarkan Order Date. Penjelasan lengkap ada di [Bab 13.2](13-monitoring-wor-sales.md#132-laporan-excel-wor-by-salesman).

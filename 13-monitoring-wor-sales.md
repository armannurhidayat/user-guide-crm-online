# 13. Monitoring WOR per Bulan per Sales Engineer

Bab ini menjelaskan cara memantau WOR **per bulan untuk setiap Sales Engineer**: jumlahnya, statusnya, nilainya, dan invoice-nya. Ada dua alat:

| Alat | Menu | Bentuk | Cocok untuk |
|---|---|---|---|
| **Dashboard WOR (Sales)** | My Dashboard › Dashboard WOR | Tabel di layar yang bisa diklik | Pemantauan harian. Melihat status WOR. Klik angka untuk membuka daftar WOR/invoice |
| **WOR By Salesman** | Sales › Reporting › WOR By Salesman | File Excel (XLSX) | Rekap nilai WOR per bulan selama setahun, untuk laporan atau rapat |

**Siapa yang memakai:**
- Sales Engineer: memantau WOR miliknya.
- Manager Sales: memantau timnya.
- Direksi: memantau semua Sales.

## 13.1 Dashboard WOR (Sales)

### Membuka dashboard

1. Buka aplikasi **My Dashboard**.
2. Klik menu **Dashboard WOR**.
3. Dashboard langsung tampil dengan filter **Year** (tahun berjalan).

![Dashboard WOR: menu dan filter periode](images/13-monitoring-wor/01-dashboard-wor-filter.png)

### Data yang tampil sesuai peran

| Peran | Data yang tampil | Grup akses yang dicek (untuk admin) |
|---|---|---|
| Direksi | Semua WOR dari semua Sales | *Sales SF Module / Director Sales Marketing*, *Sales SF Module / President Director*, *Sales Radar PC Module / F&A Director*, *Sales Radar PC Module / T&E Director* |
| Manager Sales | WOR milik Sales yang departemennya termasuk departemen manager tersebut | *Sales SF Module / Manager* |
| Sales Engineer | Hanya WOR dengan **Sales** = dirinya sendiri | *Sales Radar Module / Editor* |
| Pengguna lain (misalnya Engineering, Estimator, Sales Support) | Dashboard kosong. Pakai menu daftar WOR | – |

> **Perhatian Manager Sales.** Saat ini dashboard menampilkan error *"column u.department_id does not exist"* untuk Manager Sales. Ini masalah sistem, bukan kesalahan Anda. Akibatnya, tampilan "WOR departemen saya" belum bisa dipakai. Sampai diperbaiki, gunakan **Sales › WOR › WOR** dengan filter atau Group By Sales. Bisa juga memakai laporan Excel WOR By Salesman (Bab 13.2). Detail untuk tim IT ada di [Lampiran 2](lampiran-catatan-temuan.md#akses-user-vs-matriks-akess-all-userxlsx).

Kalau dashboard Anda kosong padahal seharusnya ada data, minta admin memeriksa grup akses Anda. Untuk Manager Sales, minta juga admin memeriksa data departemen Anda.

### Memilih periode

Klik salah satu tombol filter: **Day**, **Week**, **Month**, **Year**, atau **Custom**. Semua tabel (kecuali Revenue Invoice) dihitung dari **tanggal WOR dibuat**, bukan dari Order Date.

| Filter | Periode |
|---|---|
| Day | Hari ini |
| Week | Senin–Minggu minggu ini |
| Month | Tanggal 1 sampai akhir bulan ini |
| Year | 1 Januari–31 Desember tahun ini (pilihan awal) |
| Custom | Isi tanggal awal dan tanggal akhir, lalu klik **APPLY** |

![Filter Custom: isi dua tanggal lalu APPLY](images/13-monitoring-wor/06-custom-filter.png)

> **Perhatian.** Saat ini WOR yang dibuat **pada tanggal terakhir periode** belum ikut terhitung. Sistem membaca batas akhir sebagai pukul 00:00 di tanggal itu. Akibatnya filter **Day** hampir selalu kosong. Untuk Custom, isi tanggal akhir **satu hari setelah** tanggal yang Anda inginkan. Temuan ini sudah dicatat untuk tim IT ([Lampiran 2](lampiran-catatan-temuan.md)).

### Tabel 1 – WOR Summary by Sales

Tabel ini berisi satu baris per Sales Engineer. Setiap baris menunjukkan:
- jumlah WOR per **Category** (Workshop Repair, Onsite Repair, Field Service, Reverse Engineering, Trading, Electrical, Other, Internal JOB),
- jumlah WOR per **Status** (Not Start, In Progress, Finished, Completed, Hold, Closed),
- **Total** WOR,
- **Value** (total harga WOR).

Cara membaca:
- Baris **No Sales** berisi WOR yang belum diisi Sales-nya.
- Baris **Grand Total** adalah jumlah seluruh baris.
- **Not Start** sama dengan status WOR *No Start*.
- Kolom Total juga menghitung WOR dengan status lain yang tidak punya kolom sendiri (misalnya Draft atau Warranty). Karena itu Total bisa lebih besar dari jumlah kolom status.

![WOR Summary by Sales](images/13-monitoring-wor/02-wor-summary-by-sales.png)

**Klik angka** untuk membuka daftar WOR di balik angka itu. Catatan: kalau Anda klik angka di kolom Category atau Status, yang terbuka adalah **semua** WOR Sales tersebut untuk kategori/status itu, tanpa batas periode. Jadi isi daftarnya bisa lebih banyak dari angka di tabel.

### Tabel 2 – WOR Summaries by Month

Isinya sama dengan Tabel 1 (Category, Status, Total, Value). Bedanya, tabel ini dikelompokkan **per bulan** WOR dibuat, bukan per Sales. Pakai tabel ini untuk melihat tren jumlah WOR baru dari bulan ke bulan. Klik angka untuk membuka daftar WOR bulan tersebut.

![WOR Summaries by Month](images/13-monitoring-wor/03-wor-summaries-by-month.png)

### Tabel 3 – WOR Summaries Sales vs Month

Ini tabel utama untuk melihat **progress per bulan per Sales Engineer**:
- baris = Sales,
- kolom = bulan **Jan–Dec**,
- isi sel = jumlah WOR yang dibuat pada bulan itu,
- ditambah kolom **Total** dan **Total Value** per Sales.

Warna sel membantu membaca dengan cepat:

| Warna | Jumlah WOR di bulan itu |
|---|---|
| Abu-abu | 0 |
| Ungu | 1–4 |
| Ungu gelap | 5–14 |
| Ungu lebih gelap | 15–29 |
| Ungu paling gelap | 30 atau lebih |

![WOR Summaries Sales vs Month](images/13-monitoring-wor/04-wor-sales-vs-month.png)

**Klik angka bulan** untuk membuka daftar WOR Sales tersebut pada bulan itu. Judul daftar menunjukkan nama Sales dan bulannya, misalnya *Administrator - Desember 2026*. Di daftar ini Anda bisa melihat nomor WOR, customer, Total Price, Total Invoice, persentase yang sudah ditagih, dan status. Klik baris untuk membuka form WOR.

![Daftar WOR hasil klik sel bulan](images/13-monitoring-wor/07-drilldown-sales-month.png)

> Bulan di daftar hasil klik mengikuti **tahun berjalan**. Kalau Anda memakai filter Custom, tahunnya mengikuti tahun dari tanggal awal.

### Tabel 4 – Revenue Invoice

Tabel ini berisi nilai **invoice customer** per Sales per bulan, ditambah **Total Invoice** setahun. Bulannya berdasarkan **Invoice Date**, bukan tanggal WOR dibuat. Invoice ikut dihitung kalau:

- tipenya Customer Invoice, dengan status **Draft** atau **Posted**,
- status pembayarannya **Paid** atau **Not Paid**,
- *Source Document* invoice = nomor WOR, dan WOR tersebut punya Sales.

Nilai ditampilkan dalam rupiah tanpa desimal. Tanda **-** berarti tidak ada invoice di bulan itu. Klik nilai (termasuk Total Invoice) untuk membuka daftar invoice yang membentuk angka itu.

![Revenue Invoice](images/13-monitoring-wor/05-revenue-invoice.png)

> Invoice yang dibayar sebagian (*Partial*) atau sedang diproses pembayarannya (*In Payment*) tidak ikut dihitung. WOR tanpa Sales juga tidak muncul di tabel ini. Hal ini sudah dicatat di [Lampiran 2](lampiran-catatan-temuan.md).

## 13.2 Laporan Excel WOR By Salesman

### Langkah

1. Buka **Sales › Reporting › WOR By Salesman**. Menu Reporting hanya tampil untuk user dengan grup **Sales / Administrator**. Kalau menu ini tidak ada, minta admin.

   ![Menu Sales › Reporting](images/13-monitoring-wor/08-menu-reporting.png)

2. Pilih **Period** (tahun). Pilihannya 5 tahun ke belakang sampai 4 tahun ke depan. Pilihan awalnya tahun berjalan.

   ![Wizard WOR By Salesman](images/13-monitoring-wor/09-wizard-wor-by-salesman.png)

3. Klik **PRINT TO EXCEL (XLSX)**. Link file muncul di bagian *Download Report*, misalnya `WOR BY SALESMAN - PERIODE 2026_094042.xlsx`.
4. Klik link itu untuk mengunduh file.

   ![Link file Excel setelah Print](images/13-monitoring-wor/10-wizard-download.png)

Kalau pada tahun itu tidak ada WOR yang punya Sales, link file tidak muncul.

### Isi file

File diawali judul **REPORT WOR – PERIODE &lt;tahun&gt;**. Setelah itu ada satu baris per Sales Engineer:

| Kolom | Isi |
|---|---|
| No | Nomor urut |
| SALES | Nama Sales Engineer |
| INITIAL | Inisial dari data karyawan (kosong kalau belum diisi di HR) |
| AKTUAL Januari–Desember | Nilai WOR pada bulan itu |
| TOTAL | Jumlah Januari–Desember |

Baris **TOTAL** di bagian bawah menjumlahkan semua Sales. Setelah itu ada keterangan *Dicetak Oleh* dan *Tanggal Cetak*.

![Contoh isi file WOR By Salesman (Period 2026)](images/13-monitoring-wor/11-excel-wor-by-salesman.png)

Cara sistem menghitung nilai:
- Bulan diambil dari **Order Date** WOR.
- Nilai = jumlah **Unit Price** baris WOR (bukan Total Price × Qty).
- Semua Sales ikut ditampilkan. Laporan ini **tidak** dibatasi peran.
- WOR tanpa Sales tidak ikut dihitung. WOR berstatus Cancelled tetap ikut dihitung.

## 13.3 Kenapa angka Dashboard dan Excel bisa berbeda?

| | Dashboard WOR (Sales) | Excel WOR By Salesman |
|---|---|---|
| Dasar bulan | Tanggal WOR dibuat | Order Date WOR |
| Yang dihitung | Jumlah WOR (Tabel 1–3) dan nilai invoice (Tabel 4) | Nilai WOR (jumlah Unit Price) |
| Nilai WOR | Total harga WOR (Value) | Jumlah Unit Price baris WOR |
| Cakupan data | Sesuai peran user | Semua Sales |
| WOR tanpa Sales | Masuk baris **No Sales** | Tidak ikut |

Contoh: WOR dibuat bulan Desember, tetapi Order Date-nya Januari tahun depan. WOR itu masuk bulan **Desember** di Dashboard, dan bulan **Januari tahun depan** di Excel.

## 13.4 Tips pemantauan bulanan

- **Sales Engineer:** buka Tabel 3 setiap awal bulan. Klik sel bulan lalu. Cek WOR yang masih *No Start* dan termin yang belum ditagih (kolom Total Invoice dan By %).
- **Manager Sales:** bandingkan Tabel 3 (jumlah WOR baru) dengan Tabel 4 (invoice) per Sales. Dari situ terlihat siapa yang WOR-nya banyak tetapi tagihannya tertinggal.
- **Laporan bulanan/tahunan:** unduh Excel WOR By Salesman dan lampirkan ke bahan rapat. Sebutkan bahwa nilainya berdasarkan Order Date.
- Pastikan field **Sales** di setiap WOR terisi. WOR tanpa Sales hanya muncul di baris *No Sales* dashboard dan tidak masuk Excel.

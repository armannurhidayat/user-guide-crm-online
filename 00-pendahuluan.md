# 0. Pendahuluan

## 0.1 Login dan navigasi

1. Buka alamat Odoo perusahaan di browser.
2. Isi **Email/Username** dan **Password**.
3. Klik **Log in**.
4. Untuk pindah aplikasi, klik ikon **kotak-kotak (Apps)** di kiri atas.

Aplikasi yang dipakai dalam alur CRM:

| Aplikasi | Menu penting | Dipakai untuk |
|---|---|---|
| **Radar** | Radar › Radar, Radar › Selling Price Form (SF), Projection Plan, Monitoring, Master Data, Configuration | Peluang penjualan, harga jual, RKAP |
| **Project** | Scope Of Work (SOW), Projects | Lingkup pekerjaan dan pelaksanaan job |
| **Sales** | WOR › WOR Draft, WOR › WOR, Production Cost (PC), Contracts, Bond, Reporting, Configuration | Estimasi biaya, job order, jaminan |
| **Schedule Invoice** | Schedule Invoice | Penjadwalan dan pembuatan invoice (tim Finance/AR) |
| **Commercial Documents** | Radar Document, WOR Document | Upload dokumen pendukung Radar dan WOR oleh PIC dokumen |
| **Instruction** | Delivery Instruction (DI), Pickup Instruction (PI) | Instruksi jemput/kirim barang ke Logistik |
| **Inventory** | Operations › Shipping › Delivery | Delivery Order (DO) |
| **My Dashboard** | Dashboard Radar, Dashboard WOR, Dashboard Analysis, Dashboard Production Cost | Pemantauan, termasuk WOR per bulan per Sales Engineer ([Bab 13](13-monitoring-wor-sales.md)) |

### Elemen layar yang sering dipakai

- **Statusbar (kanan atas form).** Bagian ini menunjukkan posisi dokumen, misalnya `DRAFT › APPROVE › LOGISTIC APPROVAL › IN PROGRESS › DONE`. Stage yang sedang aktif berwarna ungu. Stage tidak bisa diklik langsung. Dokumen hanya pindah stage lewat tombol, misalnya **CONFIRM** atau **WIN**.
- **Tombol aksi (kiri atas form).** Contohnya CONFIRM, CORRECTION, PRINT SPH. Tombol yang tampil tergantung stage dokumen **dan** hak akses Anda.
- **Smart button (kanan atas di dalam form).** Contohnya `1 Record SOW`. Klik untuk langsung membuka dokumen terkait.
- **Chatter (bagian bawah form).** Berisi riwayat perubahan, email yang terkirim, dan catatan. Klik **Log note** untuk menulis catatan internal.
- **Ikon awan (Save) dan panah putar (Discard).** Kedua ikon ini muncul di sebelah judul kalau ada perubahan yang belum disimpan. Klik awan untuk menyimpan. Klik panah putar untuk membatalkan perubahan.

## 0.2 Istilah

### Istilah bisnis

| Istilah | Arti |
|---|---|
| **RKAP / Projection Plan** | Rencana penjualan tahunan. Isinya daftar peluang yang sudah direncanakan (planned opportunity) |
| **Radar** | Satu peluang penjualan untuk satu pekerjaan customer |
| **Planned / Unplanned** | Planned = Radar yang berasal dari baris RKAP. Unplanned = Radar di luar RKAP |
| **OE Value** | Owner Estimate: perkiraan nilai pekerjaan dari customer |
| **SOW** | Scope of Work: rincian pekerjaan (task), material, equipment, dan overhead |
| **PC** | Production Cost: estimasi biaya produksi |
| **COGS** | Cost of Goods Sold: total biaya produksi hasil hitungan PC |
| **SF** | Selling Price Form: perhitungan harga jual dan margin |
| **Margin / Mark Up** | Margin = selisih harga jual dan biaya. Mark Up = persentase yang ditambahkan ke biaya untuk mendapat harga jual |
| **SPH** | Surat Penawaran Harga (Quotation) ke customer |
| **Radar Resume** | Analisa alasan menang/kalah (Reason Win/Lost) setelah Radar ditutup |
| **WOR Draft** | Draft Work Order Release: permintaan rilis job yang perlu disetujui dulu |
| **WOR** | Work Order Release: job resmi. Di sistem, WOR tercatat sebagai Sales Order |
| **Termin / Invoice Plan** | Jadwal penagihan per persentase nilai kontrak |
| **Bond** | Surat jaminan bank: Bid (jaminan penawaran), Performance (jaminan pelaksanaan), Maintenance (jaminan pemeliharaan) |
| **PI / SPPB** | Pick up Instruction: perintah jemput barang ke Logistik |
| **DI** | Delivery Instruction: perintah kirim barang ke Logistik |
| **DO** | Delivery Order: dokumen pengiriman Logistik. DO dibuat otomatis dari DI |
| **DHO** | Document Hand Over: dokumen yang diserahkan ke Logistik (PO, LOI, SPMK, Others) |
| **DMS** | Document Management System: tempat menyimpan file dokumen pendukung |
| **PIC** | Person in Charge: orang atau jabatan yang bertanggung jawab atas suatu tugas atau dokumen |
| **TKDN** | Tingkat Komponen Dalam Negeri |
| **KSO** | Kerja Sama Operasi. Customer KSO punya End User (pemakai akhir) |

### Istilah di layar Odoo

| Istilah | Arti |
|---|---|
| **Stage** | Tahap dokumen, misalnya Draft, Approve, Done. Lihat statusbar di kanan atas form |
| **Confirm** | Tombol untuk meneruskan dokumen ke stage berikutnya. Di stage approval, Confirm berarti menyetujui |
| **Approve / approval** | Persetujuan atasan atau pejabat yang berwenang |
| **Correction** | Tombol untuk mengembalikan dokumen agar diperbaiki. Alasannya wajib diisi |
| **Reset To Draft** | Tombol untuk mengembalikan dokumen ke stage Draft supaya bisa diubah lagi |
| **Field** | Kotak isian di form. Tanda bintang (*) berarti wajib diisi |
| **Tab** | Halaman di bagian bawah form, misalnya tab Equipment atau tab Invoice Plan |
| **Wizard / pop-up** | Jendela kecil yang muncul untuk mengisi data tambahan |
| **Kanban / List** | Dua cara melihat daftar: kartu per stage (Kanban) atau tabel (List) |
| **Filter / Group By** | Menyaring daftar / mengelompokkan daftar, dari kotak pencarian di atas daftar |
| **Grup akses** | Hak akses user di Odoo. Grup diatur oleh admin dan menentukan menu serta tombol yang tampil |

## 0.3 Peran dan hak akses

Hak akses setiap peran mengikuti matriks resmi di file **Akess All User.xlsx**, tab **User Radar & Sales**. Matriks ini memakai kode berikut:

| Kode | Arti |
|---|---|
| **C** | Create: membuat dan mengajukan dokumen |
| **E** | Edit: mengubah dokumen yang sudah ada |
| **A** | Approve: menyetujui (Confirm) dokumen di stage approval |
| **R** | Read only: hanya melihat |
| **-** | Tidak punya akses |

### Matriks akses per peran

| Peran (jabatan · bagian) | Radar | SOW | PC | SF | WOR Draft | WOR | Customer Survey | Bond | Instruction (PI/DI) |
|---|---|---|---|---|---|---|---|---|---|
| **Sales Engineer** (Supervisor · Sales Area ISA 1, ISA 2, OEM & International Service) | C | R | R | C | C | E | R | C | C |
| **Manager Sales** (Junior Manager / Manager · Sales Area) | R | R | A | A | A | R | R | A | - |
| **Engineer** (Supervisor · Engineering, Material, Inspection) | R | C | - | - | - | - | - | - | - |
| **Engineer Manager** (Junior Manager · Engineering) | R | A | - | - | - | - | - | - | - |
| **PPIC SPV** (Supervisor · Business & Planning / PPIC) | R | A & E | - | - | - | - | - | - | - |
| **B&P Manager** (Junior Manager · Business & Planning) | R | A | - | - | - | - | - | - | - |
| **Pricing & Sales Estimator SPV** (Supervisor · Sales Support) | R | A & E | C | - | - | - | - | - | - |
| **Estimator** (Jr. Staff · Sales Support) | R | R | C | - | - | - | - | - | - |
| **Sales Support SPV** (Supervisor · Sales Support) | R | R | R | R | R | R | C | R | R |
| **Sales Support Staff** (Sr. Staff · Sales Support) | - | - | - | - | - | R | C | - | - |
| **President Director** (BOD) | R | R | A | A | R | R | - | - | - |
| **T&E Director** (BOD) | R | R | A | - | - | R | - | - | - |
| **Director Sales & Marketing** (BOD) | R | R | R | A | R | R | R | - | - |

Dalam guide ini, Pricing & Sales Estimator SPV juga disingkat **PSES SPV**.

Beberapa peran lain tidak ada di tab ini, tetapi ikut alur CRM di tahap tertentu:
- **Finance / Verifikasi**: verifikasi Bond dan Schedule Invoice.
- **WH Chief** dan **SPV Logistik**: approval PI, DI, dan DO.
- **PIC Dokumen**: upload dokumen pendukung WOR/Radar.

Hak akses mereka ada di tab lain pada file yang sama.

### Grup Odoo yang dibutuhkan untuk setiap tugas

Tombol **Confirm** hanya muncul kalau user punya grup akses yang terdaftar di stage tersebut. Tabel ini dipakai untuk **memberi tahu admin** grup apa yang Anda butuhkan. Admin mengaturnya di Settings › Users › tab Access Rights.

| Tugas | Peran menurut matriks | Grup Odoo yang dicek sistem |
|---|---|---|
| Membuat Radar, Sales Activity, Send To Inquiry, Win/Lost | Sales Engineer | Sales Radar Module / **Editor** (+ Sales Activity, Create Doc Bid Bond) |
| Menugaskan engineer di SOW (stage Draft) | Engineer Manager | Engineering Scope of Work Module / **Engineer Manager** |
| Menyusun SOW (stage Engineering SPV) | Engineer | Engineering Scope of Work Module / **User** |
| Approve SOW: Engineer Manager · PPIC SPV · B&P Manager · Pricing & Sales Estimator SPV | Engineer Manager · PPIC SPV · B&P Manager · PSES SPV | Engineering Scope of Work Module / **Engineer Manager** · **PPIC Spv** · **B&P MGR** · **Spv Pricing & Sales Estimator** |
| Mengisi PC dan Confirm dari Draft | Estimator, PSES SPV | Sales PC Module / **User** |
| Approve PC di stage SPV Pricing & Sales Estimator | PSES SPV | Sales PC Module / **Pricing & Sales Estimator SPV** |
| Confirm PC di stage Sales Engineer | Sales Engineer | Sales PC Module / **Sales Engineer** |
| Approve PC (sesuai nilai COGS) | Manager Sales, T&E Director, F&A Director, President Director | Sales PC Module / **Manager** · **T&E Director** · **F&A Director** · **President Director** |
| Membuat SF (tombol **CREATE SF** di PC Done) | Estimator | Sales PC Module / **User** |
| Mengisi harga di SF (Set Goal) dan Confirm | Sales Engineer | Sales SF Module / **User** |
| Approve SF (sesuai nilai jual) | Manager Sales, Director Sales & Marketing, President Director | Sales SF Module / **Manager** · **Director Sales Marketing** · **President Director** |
| Mengisi WOR Draft (stage Draft) | Sales Engineer | Sales Radar Module / **Editor** |
| Approve WOR Draft (stage Manager Approval) | Manager Sales | Sales SF Module / **Manager** |
| Confirm Budgeting WOR Draft (membuat WOR) | PSES SPV | Sales PC Module / **Pricing & Sales Estimator SPV** |
| Mengubah WOR (Invoice Plan, Update, dokumen) | Sales Engineer | Sales / **User: Own Documents Only** (hak ubah) + Sales Radar Module / **Editor** (membatasi ke WOR dengan Sales = dirinya) |
| Membuat Bond (tombol Create … Bond) | Sales Engineer | Sales Radar Module / **Create Doc Bid Bond** (Bid) · Sales SF Module / **User** (Performance, Maintenance) |
| Confirm Bond di stage Draft | Sales Engineer | Sales Radar Module / **Editor** |
| Approve Bond (stage Manager) | Manager Sales | Sales SF Module / **Manager** |
| Verifikasi Bond, Schedule Invoice | Finance | Sales Bank Guarantee Module / **Verifikasi** |
| Membuat PI/DI (Draft) | Sales Engineer | Sales Radar Module / **Editor** |
| Approve PI/DI · Logistic Approval & In Progress | WH Chief · SPV Logistik | Inventory / **WH Chief** · Sales Pickup Instruction (PI) Module / **SPV Logistik** · Sales Delivery Instruction (DI) Module / **SPV Logistik** |
| Membuat Customer Survey | Sales Support SPV & Staff | Sales Customer Survey Module / **Manager** |
| Melihat Customer Survey | Sales Engineer, Manager Sales, Direksi | Sales Customer Survey Module / **User** |

> **Kalau tombol tugas Anda tidak muncul.** Minta admin menyamakan grup Anda dengan tabel di atas. Pada 16-12-2026 grup user di server dev dan lokal sudah disesuaikan dengan matriks, dan stage Manager Approval WOR Draft serta stage Manager Bond sudah memakai grup Manager Sales (lihat [Akses User untuk Demo](demo/akses-user-lokal.md)). Daftar perbedaan untuk admin ada di [Lampiran 2](lampiran-catatan-temuan.md#akses-user-vs-matriks-akess-all-userxlsx).

## 0.4 Aturan umum yang berlaku di banyak dokumen

1. **Confirm = maju satu stage.** Setiap kali Anda klik **CONFIRM**, dokumen pindah ke stage berikutnya.
2. **Approval PC dan SF berdasarkan nilai.** Setiap approver punya batas nilai. Kalau nilai dokumen masih dalam batas approver saat itu, dokumen langsung menjadi **Done**. Dokumen tidak perlu naik ke direksi yang lebih tinggi. Khusus SF, syarat tambahannya adalah Final Margin ≥ 30%.
3. **Tanda tangan elektronik (e-signature).** Saat Anda klik Confirm di SOW, PC, SF, PI, dan DI, sistem mencatat tanda tangan elektronik Anda. Siapkan dua hal:
   - Isi **Preferences › Signature**. Tanpa ini, Confirm gagal dan muncul pesan *"User signature is not defined."*
   - Isi gambar tanda tangan di **Employee › Signature**. Gambar inilah yang tercetak di dokumen. Kalau kosong, kotak tanda tangan di hasil print tetap kosong.
4. **Correction dan Reset To Draft.** Kalau dokumen perlu diperbaiki, klik **CORRECTION** dan isi alasannya (Remarks). Dokumen pindah ke stage **Correction** dan alasannya tercatat di chatter. Setelah itu klik **RESET TO DRAFT**. Dokumen kembali ke Draft, bisa diperbaiki, lalu diajukan ulang.
5. **Isian terkunci setelah Draft.** Sebagian besar field hanya bisa diubah di stage awal (Draft atau Prospecting).
6. **Dokumen hanya bisa dihapus di stage Draft.** Di stage lain, muncul pesan *"Cannot delete non draft record! …"*

## 0.5 Persiapan sebelum demo atau pemakaian pertama

Cek hal-hal berikut dulu, supaya alur dari Radar sampai Customer Survey tidak tertahan di tengah jalan:

| Yang disiapkan | Dipakai di | Oleh |
|---|---|---|
| Grup user sesuai tabel [§0.3](00-pendahuluan.md#03-peran-dan-hak-akses) untuk setiap pelaku dan approver | Semua stage | Admin |
| **Preferences › Signature** dan **Employee › Signature** untuk semua user yang meng-Confirm SOW, PC, SF, PI, dan DI (termasuk approver dan WH Chief) | Confirm dan print | Setiap user / HR |
| **Projection Plan (RKAP) tahun berjalan** | Create Unplan Radar, WOR Draft urgent ([Bab 1.1](01-radar.md#11-projection-plan-rkap)) | RKAP Manager |
| Master **Customer** (Is Customer) dengan kontak PIC, dan master **Equipment** customer | Radar, PI, DI ([Bab 11.4](11-konfigurasi.md#114-master-lain)) | Admin |
| **Assignment Type** user (Settings › Users): SOW/Both untuk Engineer, PC/Both untuk Estimator | Assigned To di SOW dan Generate PC ([Bab 2](02-sow-pc-sf.md)) | Admin |
| **Kurs mata uang hari ini** (kalau PC punya Material Import) | Confirm PC | Finance |
| Jabatan user **PIC dokumen** sesuai Type Document Attach, supaya dokumen Radar/WOR bisa di-upload | Print SPH, Win, Schedule Invoice | Admin / HR |
| **Journal** penjualan | Create Invoice ([Bab 6](06-invoice.md)) | Finance |
| Task Project 100% (timesheet), semua termin tertagih | WOR Finished (syarat DI), WOR Closed (syarat Customer Survey) | Operasional, Finance |

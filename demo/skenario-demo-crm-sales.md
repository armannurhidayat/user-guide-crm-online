# Skenario Demo Alur CRM & Sales

Dokumen ini adalah naskah untuk mendemokan alur CRM & Sales Taka dari awal sampai akhir kepada user, memakai **server dev** dan user yang sesuai dengan matriks akses **Akess All User.xlsx** (tab *User Radar & Sales*). Setiap babak menyebutkan siapa yang login, langkahnya, poin yang perlu disampaikan, dan bab user guide yang menjadi rujukan.

| | |
|---|---|
| **Server** | https://taka.vitraining.com |
| **Database** | `taka.vitraining.com3` |
| **Durasi** | ± 2,5 jam inti (Babak 1–11) + 30 menit opsional (Babak 12–13) |
| **Peserta** | Sales Engineer, Manager Sales, Engineering, PPIC, B&P, Sales Support, Direksi, Finance, Commercial, Logistik |
| **Rujukan** | User guide `user-guide-crm` (buka `index.html`) |

> **Kata sandi tidak dicantumkan di dokumen ini.** Admin menyiapkan akses login setiap pemeran sebelum demo (lihat Persiapan). Kondisi server dev dicek pada 15-12-2026; ulangi daftar periksa persiapan pada H-1.

## Cerita demo

Customer **PT Demo Energi Nusantara** meminta **overhaul Gas Turbine GT-01**. Sales Engineer mengambil peluang ini dari RKAP, Engineering menyusun lingkup kerja, Estimator menghitung biaya (target COGS ± Rp 425 juta), Sales menetapkan harga jual Rp 850 juta, customer setuju, lalu job dieksekusi, ditagih termin pertamanya, unit dijemput, dan dikirim kembali.

Angka ini dipilih supaya approval melewati jalur yang menarik untuk didemokan:
- **PC** dengan COGS Rp 250–499 juta berhenti di **T&E Director** (Manager Sales → T&E Director → Done).
- **SF** Rp 850 juta dengan margin ≥ 30% berhenti di **Director Sales & Marketing** (Manager Sales → S&M Director → Done).

Kalau ingin menunjukkan approval President Director, pakai harga jual ≥ Rp 1 miliar.

## Pemeran

Pemeran dipilih dari matriks akses dan dicek ke grup user di server dev. Satu laptop bisa dipakai bergantian (logout/login), atau siapkan beberapa browser/jendela *private* agar perpindahan peran cepat.

| Peran | Nama | Login | Tugas di demo |
|---|---|---|---|
| Sales Engineer | Nugroho Tri Mukti | `nugroho@taka.co.id` | Radar, SF, Win, WOR Draft, Bond, INVOICE termin, PI, DI |
| Manager Sales | Chairiadi | `oecha.chairiadi@taka.co.id` | Approve PC, SF, WOR Draft, Bond |
| Engineer | Galih Putu Hasbari | `galih@taka.co.id` | Menyusun task SOW |
| Engineer Manager | Khoirul Manun | `khoirulmanun@taka.co.id` | Approve SOW |
| PPIC SPV | Kukuh Yulianto | `kukuh@taka.co.id` | Mengisi jam kerja SOW, progress task Project |
| B&P Manager | Iis Irma Lisnawati | `iis@taka.co.id` | Approve SOW |
| Pricing & Sales Estimator SPV | Fathurrahman Santosa | `fathur.santosa@taka.co.id` | Approve SOW & PC, Generate PC, Budgeting WOR Draft |
| Estimator | Linda Purnamasari | `lindapurn@taka.co.id` | Mengisi biaya PC |
| T&E Director | Devinal Afrizal | `devinal@taka.co.id` | Approve PC (COGS 250–499 jt) |
| Director Sales & Marketing | Ramadhani Zulfianto | `ramadhani@taka.co.id` | Approve SF (500–999 jt) |
| President Director (opsional) | Andi Purnomo | `andi.purnomo@taka.co.id` | Approve PC/SF ≥ 1 M |
| PIC Dokumen (NDT Inspector) | M Ezar Setiawan | `ndt@taka.co.id` | Upload PMI (Radar Document), dokumen WOR |
| Finance / Verifikasi | Anwar Setiawan | `anwar.setiawan@taka.co.id` | Verifikasi Bond, Create Invoice |
| Commercial | Ika Susilowati | `ika.susilowati@taka.co.id` | WOR Completed & Closed |
| WH Chief | Kelvin Aji Saputro | `kelvin@taka.co.id` | Approve PI/DI |
| SPV Logistik | Kiki Kurniawan | `kiki@taka.co.id` | Logistic Approval & In Progress PI/DI, approve DO |
| Sales Support SPV | Irine Kartika Kristi | `irine@taka.co.id` | Customer Survey |
| Admin | Administrator | `admin` | Persiapan data, langkah yang hanya bisa admin (lihat catatan) |

**Catatan B&P Manager:** sesuai matriks, approver B&P Manager adalah Iis Irma Lisnawati. Di server lokal Iis sudah diberi grup *B&P MGR*; di server dev grup itu masih dimiliki Bangun Adi Wibowo, jadi beri Iis grup tersebut atau pakai Bangun bila demo di dev.

## Persiapan (H-1)

### Akses

Akses setiap pemeran sudah direview terhadap matriks dan dicek per langkah demo (laporan lengkap: [Review Akses User Server Dev](review-akses-dev.md)). Pada 15-12-2026 lima hambatan sudah diperbaiki di server dev:

| # | Yang diperbaiki | Langkah demo yang terbuka |
|---|---|---|
| B1 | Ketujuh Sales Engineer diberi grup *Sales Projection Planning (RKAP) / User* | Babak 1: Radar › New (pop-up RKAP) dan Create Unplan Radar |
| B2 | *Sales Area* ditambahkan ke *Allowed Departments* Burhanudin, Chairiadi, Ricky | Babak 5: Manager Sales melihat dan approve SF tim |
| B3 | Stage WOR Draft *Manager Approval* memakai grup *Sales SF Module / Manager* (sebelumnya *Sales Radar Module / Manager*) | Babak 7: Manager Sales approve WOR Draft |
| B4 | Hak akses wizard Generate PC untuk grup *Engineering Scope of Work Module / Spv Pricing & Sales Estimator* | Babak 3: PSES SPV klik Generate PC |
| B5 | Grup *Project / User* ditambahkan ke stage Project *No Start* | Babak 8: Project No Start → In Progress oleh tim operasional |

Masih perlu diperhatikan:

| # | Hal | Tindakan |
|---|---|---|
| P3 | Grup *B&P MGR* dimiliki Bangun Adi Wibowo, bukan Iis (matriks). | Pakai Bangun saat demo, atau beri Iis grup *B&P MGR*. |
| P4 | Dashboard Radar/WOR kemungkinan error untuk grup *Sales SF Module / Manager* (temuan A5 di Lampiran 2). | Demokan dashboard sebagai Sales Engineer dan Director S&M; untuk Manager Sales gunakan daftar WOR dengan filter Sales. |
| P5 | Kata sandi pemeran. | Admin menyiapkan akses login setiap pemeran dan membagikannya secara terpisah dari dokumen ini. |

### Data yang perlu disiapkan

| # | Item | Kondisi di dev (15-12-2026) | Tindakan |
|---|---|---|---|
| D1 | **RKAP** tahun berjalan | RKAP 2026 dan 2027 ada; Nugroho punya 11 baris RKAP yang belum punya Radar. | Pilih satu baris RKAP Nugroho untuk Babak 1, atau pakai *Create Unplan Radar*. |
| D2 | **Customer** *PT Demo Energi Nusantara* beserta kontak (PIC) | Belum ada. | Admin membuat customer (centang *Is Customer*), alamat, dan kontak PIC; atau pakai customer yang ada. |
| D3 | **Equipment** milik customer (mis. *DEMO Gas Turbine GT-01*) | – | Buat di **Radar › Master Data › Equipment** (wajib Tag Number, Year, Model Type, Rotation, Power, Customer, Category, Manufacturer). |
| D4 | **Kurs USD** hari ini | Kurs terakhir 11-12-2026. | Hindari Material **Import** di PC, atau minta Finance mengisi kurs pada hari demo (PC akan menolak Confirm tanpa kurs hari ini). |
| D5a | **Assignment Type** user (Settings › Users) | Galih = SOW, Linda = PC, Fathurrahman = PC. | Tidak ada; dipakai untuk *Assigned To* di SOW dan Generate PC. |
| D5 | **Signature** di Preferences | Semua pemeran sudah mengisi. | Tidak ada. Tanpa signature, Confirm gagal dengan pesan *"User signature is not defined."* |
| D6 | Gambar tanda tangan di **Employee › Signature** | Kosong untuk Khoirul Manun, Linda Purnamasari, Ezra, Christophorus, Arian, Tiara. | Opsional; kotak tanda tangan di print akan kosong untuk mereka. |
| D7 | File contoh | – | Siapkan PDF kecil untuk lampiran (PMI, PO customer, dokumen Bond, foto pickup) dan Excel task SOW (format di Bab 2.1). |
| D8 | Email | Server dev mengirim email notifikasi. | Pastikan email tidak terkirim ke customer sungguhan (pakai alamat email kontak dummy). |

### Daftar periksa H-1

- [ ] Semua pemeran bisa login dan melihat menu yang dibutuhkan.
- [ ] Perbaikan B1–B5 masih berlaku (lihat Review Akses); P3 sudah diputuskan.
- [ ] Customer, kontak, dan equipment demo tersedia.
- [ ] File contoh tersedia di laptop presenter.
- [ ] Gladi singkat Babak 1–3 untuk memastikan nomor dokumen dan tombol muncul.

## Alur demo

Catat nomor dokumen yang terbentuk di tabel **Catatan hasil demo** di bagian akhir.

### Babak 0 – Pembukaan (5 menit)

**Login:** siapa saja. Tunjukkan peta alur di `index.html` (Beranda), aplikasi yang dipakai (Radar, Project, Sales, Schedule Invoice, Commercial Documents, Instruction, My Dashboard), dan aturan umum: stage dan tombol **Confirm**, approval berdasarkan nilai, e-signature, Correction → Reset To Draft. *(Bab 0)*

### Babak 1 – Radar dari RKAP (15 menit)

**Login:** Nugroho (Sales Engineer). *(Bab 1.1–1.3)*

1. **Radar › Projection Plan**: buka RKAP 2026, jelaskan Planned vs Unplanned.
2. **Radar › Radar › New**: pop-up *Select Planned Opportunity*. Centang **tepat satu** baris RKAP Nugroho, klik **Create Plan Radar** (alternatif: **Create Unplan Radar**).
3. Lengkapi form Radar: Customer, PIC Contact, Closing Date, **Period** (wajib), OE Value, tab **Equipment** (equipment demo), KSO = Non KSO.
4. Tombol **SALES ACTIVITY**: catat kunjungan (Visit). Tanpa Sales Activity, Send To Inquiry ditolak.
5. Tab **RKS/KAK/TOR/SOW**: upload dokumen tender lewat **Open DMS** (wajib sesuai jabatan Sales; tanpa ini muncul *"Please upload all required documents in the RKS/KAK/TOR/SOW tab…"*).
6. Klik **SEND TO INQUIRY**. Tunjukkan: stage **Inquiry**, smart button **SOW** (SOW Draft dibuat otomatis), tab **Document Support** (PMI wajib, PIC NDT Inspector).

**Poin:** Radar milik Sales Engineer; Manager Sales hanya melihat (matriks Radar: Sales Engineer **C**, lainnya **R**).

### Babak 2 – Upload dokumen Radar (5 menit, bisa paralel)

**Login:** M Ezar Setiawan (NDT Inspector). *(Bab 1.4 – Document Support)*

1. **Commercial Documents › Radar Document**, cari nomor Radar.
2. Upload file PMI. Dokumen ini wajib sebelum Print SPH dan Win.

### Babak 3 – Scope of Work (20 menit)

*(Bab 2.1)* Urutan stage SOW di server dev dan siapa yang Confirm:

| Stage | Login | Aktivitas |
|---|---|---|
| Draft | Khoirul (Engineer Manager) | Isi **Assigned To** (engineer), Confirm |
| Engineering SPV | Galih (Engineer) | Susun Labour Task (**Import Excel** / Add Task), Material, Equipment; Confirm |
| Engineer Manager | Khoirul | Review, Confirm |
| PPIC SPV | Kukuh | Isi **Unit, Man Power, Shifts, Day, Hours** per task; Confirm |
| B&P Manager | Iis | Review, Confirm |
| Pricing & Sales Estimator SPV | Fathurrahman | Review akhir, Confirm → **Done** |

Di SOW Done, Fathurrahman klik **GENERATE PC**.

> Di server dev, Confirm stage Draft dipegang Engineer Manager dan stage Engineering SPV dipegang Engineer. Urutan ini berbeda dengan tabel Bab 2.1 yang dibuat dari database lokal; sampaikan sesuai yang tampil di dev.

**Poin:** matriks SOW: Engineer **C**, Engineer Manager & B&P Manager **A**, PPIC SPV & PSES SPV **A & E**, Sales **R**.

### Babak 4 – Production Cost (20 menit)

*(Bab 2.2)*

1. **Login Linda (Estimator):** **Sales › Production Cost (PC)**, buka PC dari SOW. Isi Shop Rate di Labour, Material **Local** (hindari Import bila kurs hari ini belum ada, D4), Equipment, Overhead. Targetkan **Total COGS Rp 250–499 juta**. Confirm.
2. **Login Fathurrahman:** stage *SPV Pricing & Sales Estimator* → Confirm.
3. **Login Nugroho:** stage *Sales Engineer* → Confirm. *(Catatan: matriks menulis PC = R untuk Sales Engineer, tetapi alur sistem mewajibkan Confirm ini; lihat Lampiran 2 A2.)*
4. **Login Chairiadi:** stage *Manager Sales* → Confirm. Karena COGS > Rp 249.999.999, PC lanjut ke T&E Director.
5. **Login Devinal:** stage *T&E Director* → Confirm → **Done**.

**Poin:** tabel batas approval PC (Manager Sales < 250 jt, T&E 250–499 jt, F&A 500–999 jt, Presdir ≥ 1 M); dokumen lompat ke Done di approver yang batasnya sesuai.

### Babak 5 – Selling Price Form (15 menit)

*(Bab 2.3)*

1. **Login Linda (Estimator):** di PC Done klik **CREATE SF**. **Login Nugroho:** buka SF Draft, pilih **Include PPN**, isi **Final Total Selling Price** Rp 850.000.000, klik **SET GOAL** (Mark Up dan margin dihitung otomatis). Tunjukkan tab Marketing Summary. Confirm.
2. **Login Chairiadi:** stage *Manager Sales* → Confirm (nilai > Rp 499.999.999, lanjut).
3. **Login Ramadhani:** stage *S&M Director* → Confirm → **Done** (margin ≥ 30%).
4. **Login Nugroho:** **SEND TO QUOTATION**. Radar pindah ke **Quotation**; nomor SOW/PC/SF dan harga tampil di Radar.

**Poin:** kalau margin < 30%, SF harus naik berurutan sampai President Director.

### Babak 6 – Quotation, SPH & Win (15 menit)

**Login:** Nugroho. *(Bab 1.4–1.5, Bab 9 SPH)*

1. **PRINT SPH**: lengkapi Attn, tab Scope Of Work (isi manual bila kosong), price schedule, term & condition, lalu **Save & Print Preview**. Tunjukkan hasil print.
2. Klik **WIN**. Kalau masih ada dokumen wajib yang belum di-upload, muncul **Check Attachment** (bisa didemokan sebelum Babak 2 dijalankan).
3. Wizard **Create Analysis**: pilih Reason Win, isi kompetitor, **GENERATE**.
4. Tunjukkan Radar **Win**, smart button **WOR Draft**, dan Radar Resume.

**Poin:** opsi Lost, Postponed, No Quote (tabel Bab 1.5).

### Babak 7 – WOR Draft sampai WOR terbit (15 menit)

*(Bab 3)*

1. **Login Nugroho:** buka WOR Draft dari smart button. Isi **PO/SPK/LOI/RKS No.**, **Order Date**, **Delivery Date**, tab **Invoice Plan** (3 termin: 30% DP, 40% progress, 30% BAST). Confirm.
2. **Login Chairiadi:** stage *Manager Approval* → Confirm. Tunjukkan juga tombol **Correction** (alasan wajib).
3. **Login Fathurrahman:** stage *Budgeting*, cek Planned Amount di tab Budgeting → Confirm. **WOR** dan **Project** terbentuk.
4. Tunjukkan **Print › WOR Draft** (format baru) dan email *[WOR Baru]* di chatter.

**Poin:** matriks WOR Draft: Sales Engineer **C**, Manager Sales **A**; Budgeting oleh PSES SPV.

### Babak 8 – WOR, Bond & Project (20 menit)

*(Bab 4, Bab 5)*

1. **Login Nugroho:** **Sales › WOR › WOR**, buka WOR baru (No Start). Tunjukkan tab Invoice Plan, Warranty, Document Support, Schedule.
2. Klik **CREATE PERFORMANCE BOND**. Di Bond Draft isi nilai, Validity From/To (wajib), lampiran → Confirm.
3. **Login Chairiadi:** Bond stage *Manager* → Confirm.
4. **Login Anwar (Finance):** Bond stage *Verificator* → Confirm → **Done**. Tunjukkan Print Bond.
5. **Login Kukuh (PPIC, grup *Project / User*):** buka **Project** WOR ini, Confirm dari stage awal (**No Start** di dev, **To Do** di lokal) ke **In Progress**. WOR otomatis **In Progress**.

**Poin:** matriks Bond: Sales Engineer **C**, Manager Sales **A**, verifikasi Finance.

### Babak 9 – Dokumen & penagihan termin 1 (15 menit)

*(Bab 4 – WOR Document, Bab 6)*

1. **Login PIC dokumen** (sesuai jenis dokumen, mis. NDT Inspector): **Commercial Documents › WOR Document**, upload dokumen pendukung termin.
2. **Login Nugroho:** WOR tab Invoice Plan, klik **INVOICE** di termin 1, pilih dokumen, OK.
3. **Login Anwar:** aplikasi **Schedule Invoice**, pilih termin, **Action › Create Invoice**. Tunjukkan invoice Draft dan termin berstatus *Invoiced* di WOR.

**Poin:** termin harus ditagih berurutan; Lead Time invoice (Onsite dari BAST, Workshop dari DO Done).

### Babak 10 – Pick up Instruction (15 menit)

*(Bab 7)*

1. **Login Nugroho:** **Instruction › Instruction › Pickup Instruction (PI) › New**. Category *Pickup by Taka*, Type *Customer*, pilih WOR, isi alamat & kontak jemput, lampiran → Save, Confirm.
2. **Login Kelvin (WH Chief):** stage *Approve* → Confirm.
3. **Login Kiki (SPV Logistik):** stage *Logistic Approval*, isi PIC Logistic & Logistic Note → Confirm; stage *In Progress*, tambah attachment → Confirm → **Done**.
4. Tunjukkan print PI.

### Babak 11 – Eksekusi selesai, DI & DO (20 menit)

*(Bab 4 – Project, Bab 8)*

1. **Login Kukuh (PPIC):** isi progress task Project sampai 100%. Confirm Project ke **Done** (grup Project). WOR otomatis **Finished**.
2. **Login Nugroho:** **Instruction › Delivery Instruction (DI) › New** untuk WOR Finished, isi Detail Lines dan lampiran → Confirm.
3. **Login Kelvin:** DI *Approve* → Confirm.
4. **Login Kiki:** DI *Logistic Approval* → Confirm. **DO** terbentuk otomatis (Expected Arrival dari ETA DI). Approve DO sampai **Done**, lalu DI *In Progress* → **Done**.
5. Tunjukkan print DI dan DO.

### Babak 12 – Monitoring (10 menit)

*(Bab 10, Bab 13)*

1. **Login Nugroho:** **My Dashboard › Dashboard WOR**, tabel *WOR Summaries Sales vs Month*, klik sel bulan untuk drill-down; Revenue Invoice.
2. **Login Ramadhani:** dashboard yang sama dengan cakupan semua Sales.
3. **Sales › Reporting › WOR By Salesman**: Print to Excel.

> Jangan demokan dashboard sebagai Manager Sales sebelum temuan P4 diperbaiki.

### Babak 13 – Penutupan job & Customer Survey (opsional, 15 menit)

*(Bab 4 status WOR, Bab 14)*

1. Tagih termin 2 dan 3 seperti Babak 9 sampai tertagih 100%.
2. **Login Ika (Commercial):** WOR **Completed**, lalu **Closed**.
3. **Login Irine (Sales Support SPV):** **Sales › WOR › Customer Survey › New**, pilih WOR Closed, isi 10 penilaian → Confirm. Tunjukkan Customer Survey Dashboard (menu ini ada di dev, tidak ada di lokal).

> Di server dev belum ada WOR berstatus Closed, jadi babak ini hanya bisa dijalankan setelah langkah 1–2 selesai.

## Antisipasi masalah saat demo

| Gejala | Penyebab umum | Solusi cepat |
|---|---|---|
| Tombol Confirm tidak muncul | Login sebagai user yang salah, atau grup user berubah sejak review (lihat Review Akses) | Cek tabel Pemeran; pakai admin dan jelaskan peran yang seharusnya |
| *"User signature is not defined."* | Preferences › Signature kosong | Isi signature user tersebut |
| Send To Inquiry ditolak | Belum ada Sales Activity, Equipment, atau dokumen RKS/KAK/TOR/SOW | Lengkapi sesuai pesan (Bab 1.3) |
| Check Attachment saat Win / Print SPH | PMI belum di-upload | Jalankan Babak 2 |
| PC menolak Confirm soal kurs | Ada Material Import, kurs hari ini belum ada | Hapus baris Import atau minta Finance input kurs (D4) |
| SF tidak lompat ke Done | Final Margin < 30% | Naikkan harga, atau approve berurutan sampai President Director |
| Termin tidak muncul di Schedule Invoice | Saat INVOICE tidak memilih dokumen | Klik INVOICE lagi dan pilih dokumen |
| No. Jobs WOR tidak muncul di DI | WOR belum Finished | Selesaikan Project dulu (Babak 11 langkah 1) |
| Dashboard error untuk Manager Sales | Temuan A5 | Demokan dengan user lain (P4) |

Daftar pesan error lengkap ada di Bab 12.

## Catatan hasil demo

| Dokumen | Nomor | Status akhir | Catatan |
|---|---|---|---|
| Radar | | | |
| SOW | | | |
| PC | | | |
| SF | | | |
| SPH | | | |
| WOR Draft / WOR | | | |
| Project | | | |
| Bond | | | |
| Invoice termin 1 | | | |
| PI | | | |
| DI / DO | | | |
| Customer Survey | | | |

**Masukan peserta:**

| Babak | Masukan | Tindak lanjut | PIC |
|---|---|---|---|
| | | | |

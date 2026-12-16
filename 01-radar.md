# 1. Radar & Projection Plan

**Tujuan:** mencatat dan mengelola setiap peluang penjualan, dari prospek sampai menang (Win) atau kalah (Lost).
**Pelaku utama:** Sales Engineer.
**Hak akses Radar ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **C**; Manager Sales, Engineer, Engineer Manager, PPIC SPV, B&P Manager, Pricing & Sales Estimator SPV, Estimator, Sales Support SPV, dan Direksi **R**; Sales Support Staff tidak punya akses.
**Menu:** aplikasi **Radar › Radar › Radar** dan **Radar › Projection Plan**.

## Alur stage Radar

Radar bergerak melalui beberapa stage (tahap dokumen). Perpindahannya selalu lewat tombol.

```
Prospecting ──Send To Inquiry──► Inquiry ──(SF/PC Done: Send To Quotation)──► Quotation ──Win──► Win
     │                              │                                            ├─Lost──► Lost
     └─Cancel──► Cancelled          └─No Quote──► No Quote                       ├─Postponed──► Postponed
                                                                                 └─Back To Inquiry
```

| Stage | Arti | Yang terjadi otomatis |
|---|---|---|
| **Prospecting** | Peluang baru. Data masih bisa diubah | – |
| **Inquiry** | Customer meminta penawaran. Engineering mulai menyusun SOW | **SOW Draft dibuat otomatis**. PIC dokumen menerima email permintaan dokumen |
| **Quotation** | Harga sudah disetujui di internal (SF/PC Done). Penawaran dikirim ke customer | Nomor SOW/PC/SF dan nilai jual tampil di Radar |
| **Win** | Customer setuju | **WOR Draft dibuat otomatis**. Muncul jendela Radar Resume |
| **Postponed** | Ditunda. Bisa dikembalikan dengan **Back To Inquiry** | – |
| **Lost / No Quote / Cancelled** | Radar ditutup | Radar Resume (untuk Lost) |

---

## 1.1 Projection Plan (RKAP)

Projection Plan berisi target penjualan tahunan (RKAP). Setiap baris *Planned Opportunity* bisa dijadikan Radar. Radar di luar rencana tercatat di tab *Unplanned Opportunities*.

![Daftar Projection Plan](images/01-radar/00-projection-plan-list.png)

![Form Projection Plan RKAP 2026](images/01-radar/00b-projection-plan-form.png)

| Bagian | Penjelasan |
|---|---|
| Year | Tahun RKAP. Setiap tahun hanya boleh ada satu RKAP. Nama terisi otomatis "RKAP <tahun>" |
| Total PO Value Planned / UnPlan | Total nilai rencana dan total nilai di luar rencana |
| Total … Released | Nilai dari Radar yang sudah **Win** |
| Import Excel / Export Excel / Check & Update | Khusus **RKAP Manager**. Dipakai untuk mengisi atau mengunduh baris RKAP lewat Excel. **Check & Update** mencocokkan nama customer/end user dengan data customer di sistem (✔ ditemukan / ✖ tidak ditemukan). Tombol ini tidak tampil di screenshot karena user yang dipakai bukan RKAP Manager |
| Tab Planned Opportunities | SE, KSO, Type Radar, Customer, CAT, Job Description, Method, Priority, PO Value + realisasi (PO Released, WOR Released, Delivery, Invoiced) dan State |
| Tab Unplanned Opportunities | Radar yang dibuat tanpa baris rencana |

Kolom State di setiap baris mengikuti Radar terakhir dari baris itu:
- Draft: belum ada Radar.
- Process: Radar masih di Prospecting, Inquiry, atau Quotation.
- Win, Lost, Postponed, No-Quote, Cancelled: sesuai stage Radar.

![Tab Unplanned Opportunities berisi Radar demo](images/01-radar/00c-projection-plan-unplanned.png)

---

## 1.2 Membuat Radar

Buka menu **Radar › Radar › Radar**. Tampilan awalnya berupa Kanban (kartu per stage). Kartu tidak bisa digeser ke stage lain. Stage hanya berubah lewat tombol.

![Kanban Radar](images/01-radar/01-radar-kanban.png)

![List Radar](images/01-radar/02-radar-list.png)

1. Klik **New**. Hanya Sales Engineer yang bisa memakai tombol ini. User lain akan mendapat pesan *"You do not have access to create Radar."*
2. Muncul pop-up **Select Planned Opportunity**. Isinya baris RKAP Anda yang belum punya Radar. Filter awalnya *Current Year* (tahun berjalan).

   ![Pop-up Select Planned Opportunity](images/01-radar/03-popup-select-planned.png)

3. Pilih salah satu cara:
   - **Create Plan Radar.** Centang **tepat satu** baris RKAP, lalu klik tombol ini. Data RKAP (customer, deskripsi, nilai, tanggal, dan lain-lain) disalin ke Radar baru.
   - **Create Unplan Radar.** Pakai cara ini untuk peluang di luar RKAP. Isi jendela berikut:

   ![Wizard Create Unplan Radar](images/01-radar/04-wizard-unplan-radar.png)

   | Field | Keterangan |
   |---|---|
   | Projection Plan | Terisi otomatis dengan RKAP tahun berjalan. RKAP ini harus sudah dibuat |
   | Closing Date* | Perkiraan tanggal closing |
   | Sales Engineer* / Sales Manager | Sales Engineer pemilik Radar. Sales Manager terisi dari atasan Sales Engineer |
   | Type Radar* | Hanya **Normal** yang bisa dipilih. Internal dan Warranty tidak muncul di sini |
   | KSO* | Non KSO atau KSO. Kalau KSO, End User wajib diisi |
   | Customer*, Job Description* | Customer dan uraian pekerjaan |
   | Priority*, Category*, Method* | Misalnya XT, Workshop Repair, Penunjukan Langsung |
   | Duration, Period, OE Value | Durasi (hari), periode kerja, nilai perkiraan |
   | Bid Bond*, TKDN* | Apakah perlu jaminan penawaran? Apakah ada TKDN? |

   Klik **CREATE**.

4. Radar baru terbuka di stage **Prospecting** dengan nomor otomatis, misalnya `0007/RAD/1226`. Area dan PIC Contact terisi otomatis.

### Form Radar (Prospecting)

![Form Radar Prospecting](images/01-radar/05-radar-form-prospecting.png)

| Field | Keterangan |
|---|---|
| KSO / Job Internal | Kalau Job Internal = Yes, sistem otomatis mengisi Type Radar = Internal, Category = Internal JOB, dan Method = Penunjukan Langsung |
| Type Radar | Normal: harga dihitung lewat SF. Internal/Warranty: harga dihitung lewat PC |
| Closing Date, Customer, End User (KSO), PIC Contact | Data customer dan kontak |
| Area, Sales, Industry | Terisi otomatis |
| Desc*, OE Value*, Priority*, Duration & Period* | Deskripsi, nilai, prioritas, jadwal |
| Category*, Method*, Submission | Jenis pekerjaan. Kalau Method = Tender, isi juga Pra-Qualification |
| TKDN + % | Informasi TKDN |
| Detasering | Dicentang = pekerjaan **Onsite** (tenaga kerja ditempatkan di lokasi customer). Tidak dicentang = pekerjaan **Workshop** |

**Tab di form Radar:**
- **Equipment**: unit milik customer yang akan dikerjakan. Qty dan Dimension wajib diisi.
- **Competitor**: pesaing.
- **Sales Activity**: catatan aktivitas sales.
- **Document Support**: dokumen yang wajib ada, beserta jabatan PIC-nya.
- **RKS/KAK/TOR/SOW**: dokumen tender dari customer.

### Mencatat Sales Activity

1. Klik **SALES ACTIVITY**. Tombol ini butuh grup akses *Sales Activity* (lihat [Bab 0.3](00-pendahuluan.md#03-peran-dan-hak-akses)).
2. Stage, Date, dan Document terisi otomatis.
3. Pilih **Category** (Call atau Visit).
4. Isi **Remarks**.
5. Klik **Save**.

![Wizard Sales Activity](images/01-radar/06b-sales-activity-wizard.png)

![Tab Sales Activity](images/01-radar/06-radar-tab-sales-activity.png)

> **Wajib:** sebelum Send To Inquiry, harus ada minimal 1 Sales Activity di stage **Prospecting**.

---

## 1.3 Send To Inquiry

Klik **SEND TO INQUIRY**. Sistem memeriksa tiga hal:
- Sudah ada Sales Activity di stage Prospecting. Kalau belum, muncul pesan *"There is no Sales Activity record for stage 'Prospecting'. Please add it first before continuing."*
- Tab Equipment sudah terisi. Kalau belum, muncul pesan *"Equipment is still empty, please fill it in first."*
- Dokumen wajib di tab RKS/KAK/TOR/SOW (sesuai jabatan Sales) sudah di-upload lewat **Open DMS**. Kalau belum, muncul pesan *"Please upload all required documents in the RKS/KAK/TOR/SOW tab before continuing the process."*

Kalau semua lolos:
1. Radar pindah ke stage **Inquiry**.
2. **SOW Draft dibuat otomatis** (smart button **SOW**) dan diteruskan ke tim Engineering. Lihat [Bab 2](02-sow-pc-sf.md).
3. PIC dokumen yang belum upload menerima email *"Radar Document Attachment Required"*.

![Radar di stage Inquiry](images/01-radar/07-radar-form-inquiry.png)

> Selama stage Inquiry, Sales menunggu SOW, PC, dan SF selesai. Radar pindah ke **Quotation** secara otomatis saat SF di-**Send To Quotation**. Untuk Radar tipe Internal/Warranty, yang di-Send To Quotation adalah PC.

---

## 1.4 Quotation & Print SPH

Di stage Quotation, Radar menampilkan nomor SOW, PC, SF, Total COGS, dan **Final Total Selling** (harga jual akhir).

![Radar di stage Quotation](images/01-radar/08-radar-quotation.png)

Tombol yang tersedia: **Back To Inquiry, Create Bid Bond, Win, Lost, No Quote, Postponed, Print SPH, Sales Activity, Change Sales**.

### Document Support

Tab **Document Support** berisi dokumen yang wajib ada, misalnya PMI dari NDT Inspector. Semua dokumen ini harus sudah di-upload sebelum Print SPH dan Win. Yang meng-upload adalah user yang jabatannya sama dengan **PIC Document**. Admin dan user dengan grup *View Sales Attachment* juga bisa meng-upload.

Cara upload:

1. Buka menu **Commercial Documents › Radar Document**. Anda hanya melihat dokumen yang PIC-nya sesuai jabatan Anda (kecuali admin dan grup *View Sales Attachment*). Filter awalnya *No File Attached* (belum ada file). Ketik nomor Radar, lalu pilih *Search Radar for…*.
2. Klik **Upload** pada baris dokumen.
3. Form DMS terbuka dengan data yang sudah terisi (Type Radar, Document Type, Category). Klik **UPLOAD YOUR FILE**, pilih file, lalu simpan.
4. File otomatis muncul di tab Document Support Radar. Kolom **Date Upload** terisi.

![Menu Radar Document (filter Radar 0007/RAD/1226)](images/01-radar/09b-radar-document-menu.png)
![Form upload DMS dokumen Radar](images/01-radar/09c-radar-document-upload.png)

Klik tombol **Preview** di tab Document Support untuk melihat file yang sudah di-upload.

![Tab Document Support](images/01-radar/09-radar-tab-document-support.png)

### Print SPH

1. Klik **PRINT SPH**. Sistem membuat SPH baru, atau membuka SPH yang sudah ada. SPH otomatis berisi:
   - subject "Quotation for …",
   - Scope of Work dari task SOW (kalau tab Scope Of Work kosong, isi manual; isian ini wajib),
   - term & condition, part detail, dan price schedule,
   - harga dari Final Total Selling SF.
2. Lengkapi **Attn**.
3. Cek isi setiap tab.
4. Klik **SAVE**, **SAVE & PRINT PREVIEW**, atau **SEND EMAIL**.

![Wizard SPH](images/01-radar/10-print-sph-wizard.png)

---

## 1.5 Win, Lost, Postponed, No Quote

### Win

1. Klik **WIN**, lalu jawab konfirmasi *"Are you sure you want to mark this quotation as win?"*

   ![Konfirmasi Win](images/01-radar/11-win-confirm.png)

2. Kalau masih ada dokumen yang belum di-upload, muncul jendela **Check Attachment**. Stage **tidak** berubah. Klik **SEND NOTIFICATION** untuk mengingatkan PIC. Pengingat dikirim lewat email, channel *Radar Announcements*, dan To-Do.

   ![Check Attachment](images/01-radar/12-win-check-attachment.png)

3. Kalau dokumen sudah lengkap:
   - Radar menjadi **Win**.
   - **WOR Draft dibuat otomatis** dan email *[WOR Baru]* terkirim.
   - Jendela **Create Analysis** terbuka. Pilih **Reason Win** (wajib: Quality/Price/Delivery Time/Safety). Isi Notes, Competitor, dan Competitor Price. Klik **GENERATE**.

   ![Create Analysis (Reason Win)](images/01-radar/13-win-analysis-wizard.png)

   > **Penting:** stage Win dan WOR Draft sudah tersimpan sebelum jendela ini tampil. Kalau jendela ditutup tanpa klik Generate, Radar Resume tidak terbentuk.

![Radar Win dengan smart button WOR Draft](images/01-radar/14-radar-win.png)

Setelah WOR Draft disetujui dan WOR terbentuk ([Bab 3](03-wor-draft.md)), smart button **WOR** juga muncul di Radar ini.

Radar Resume ada di menu **Sales › Contracts › Radar Resume**. Radar Resume dibuat di stage Draft, lalu diproses dengan tombol **CONFIRM** sesuai alur stage-nya. Alur stage ini diatur admin di *Sales › Configuration › Analysis › Stage Radar Analysis*.

![Radar Resume](images/01-radar/15-radar-resume.png)

### Tombol penutup lainnya

| Tombol | Kapan tersedia | Hasil |
|---|---|---|
| **Lost** | Quotation | Jendela Analysis terbuka. **Reason Lost** wajib dipilih (Price, Delivery Time, Safety, Submission Failed, Administration/Technical Document, No Quote). Setelah klik **GENERATE**, stage menjadi Lost dan Radar Resume terbentuk |
| **Postponed** | Quotation | Stage menjadi Postponed. Bisa dikembalikan dengan **Back To Inquiry** (SOW/PC/SF dilepas dari Radar) |
| **No Quote** | Inquiry/Quotation, khusus Sales Engineer | Jendela alasan terbuka. Stage menjadi No Quote, dan muncul banner merah berisi alasan dan tanggal |
| **Cancel** | Prospecting/Inquiry | Stage menjadi Cancelled |
| **Back To Inquiry** | Quotation | Radar kembali ke Inquiry untuk revisi harga |
| **Create Bid Bond** | Sebelum Win/Lost/Cancelled/No Quote. Butuh grup *Create Doc Bid Bond*. Hanya sekali per Radar | Membuat Bond tipe Bid. Lihat [Bab 5](05-bond.md) |
| **Change Sales** | Semua stage. Butuh grup *Sales Radar Module / Manager* | Mengganti Sales Engineer. Dokumen turunannya ikut berganti. Menurut matriks akses, ini wewenang Manager Sales |

## Tips

- Isi Equipment dan Sales Activity sejak Prospecting, supaya Send To Inquiry tidak ditolak.
- Pantau tab Document Support. Dokumen yang belum lengkap akan menahan Print SPH dan Win.
- Pakai filter (Prospecting, Inquiry, Quotation, Win, …) di Kanban atau List untuk memantau peluang penjualan Anda.

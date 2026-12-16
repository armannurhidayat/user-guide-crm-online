# 11. Konfigurasi & Master Data (untuk Admin)

Bab ini untuk admin. Sebagian besar menu di bab ini hanya terlihat oleh **Administrator (Settings)**. Pengguna biasa cukup tahu bahwa tombol dan alur approval diatur di sini. Kalau tombol yang Anda butuhkan tidak muncul, minta admin memeriksa pengaturan di bab ini.

## 11.1 Stage & approval

Setiap dokumen yang punya stage (tahap dokumen) punya daftar stage sendiri. Pengaturannya mirip satu sama lain. Kolom yang tersedia bisa berbeda per dokumen:
- Allow Correction hanya ada di WOR Request, PI, dan DI.
- **Radar Stage tidak punya kolom Groups.** Tombol Radar hanya diatur oleh kolom Allow … dan grup bawaan setiap tombol.

| Kolom | Fungsi |
|---|---|
| Sequence | Urutan stage. Confirm memindahkan dokumen ke urutan berikutnya |
| Draft / Done / Fold | Penanda stage awal dan akhir. Fold = stage disembunyikan di statusbar |
| Allow Confirm / Allow Cancel / Allow Correction / Allow Reset To Draft / Allow Revision | Tombol yang tersedia di stage itu |
| Allow Print (PC, SOW) | Tombol Print (Excel PC / print SOW) tampil di stage itu. Saat ini belum ada stage PC/SOW yang mencentangnya (lihat [Lampiran 2](lampiran-catatan-temuan.md)) |
| **Groups** | Grup akses yang boleh menekan tombol di stage itu. Kalau kosong, tombol **Confirm** tidak muncul untuk siapa pun. Pengecualian di PI/DI: kalau Groups kosong, tombol Correction/Reset To Draft justru tampil untuk semua user |
| Is Minmax, Min / Max Value (PC, SF) | Batas nilai approval. Berlaku kalau Is Minmax dicentang. Kalau nilai dokumen masuk batas, dokumen langsung Done (untuk SF, Final Margin juga harus ≥ 30%) |
| Allow Delivery (DI) | Saat DI masuk ke stage ini, DO dibuat otomatis |

| Master stage | Menu |
|---|---|
| Radar Stage | Radar › Configuration › Radar › Radar Stage |
| SF Stage | Radar › Configuration › Selling Price Form (SF) › SF Stage |
| SOW Stage | Sales › Configuration › Scope Of Works › SOW Stage |
| PC Stage | Sales › Configuration › Production Cost › PC Stage |
| WOR Request Stage | Sales › Configuration › WOR › WOR Request Stage |
| Bond Stage | Sales › Configuration › Bond › Bond Stage |
| Stage PI / Stage DI | Sales › Configuration › Delivery and Pickup › Stage Pickup Instruction / Stage Delivery Instruction |

![Radar Stage](images/11-config/01-radar-stage.png)

Batas nilai approval (diatur di form setiap stage):
- PC (Total COGS): Manager Sales 0–249.999.999; T&E Director 250 jt–499.999.999; F&A Director 500 jt–999.999.999; President Director ≥ 1 M.
- SF (Total Selling Price): Manager Sales 0–499.999.999; S&M Director 500 jt–999.999.999; President Director ≥ 1 M.

![PC Stage – grup per stage](images/11-config/03-pc-stage.png)
![SF Stage](images/11-config/04-sf-stage.png)
![WOR Request Stage](images/11-config/05-wor-request-stage.png)
![Stage Pickup Instruction](images/11-config/07-stage-pi.png)
![Stage Delivery Instruction](images/11-config/08-stage-di.png)
![Bond Stage](images/11-config/11-bond-stage.png)

## 11.2 Type Radar

**Menu:** Radar › Configuration › Radar › Type Radar. Type Radar menentukan tiga hal:
- jalur harga (**Inquiry Req**): lewat SF atau PC,
- status invoice,
- apakah Win membuat WOR Draft/Contract.

| Type | Inquiry Req | Invoice Status | WOR Draft saat Win |
|---|---|---|---|
| Normal | SF | To Invoice | Ya |
| Warranty | PC | Nothing to Invoice | Ya |
| Internal | PC | Nothing to Invoice | Ya |

![Type Radar](images/11-config/02-type-radar.png)

## 11.3 WOR Notification

**Menu:** Sales › Configuration › WOR › WOR Notification

| Nama | Frekuensi | Isi |
|---|---|---|
| **T&E** | Sekali (Once), saat WOR Draft dibuat | Email *[WOR Baru]* ke user/unit yang didaftarkan |
| **Sales** | Setiap hari (Daily) sampai Done | Email *[Reminder]* ke Sales pemilik draft (dan user yang didaftarkan, kalau ada), ditambah To-Do untuk Sales. Terkirim otomatis pukul 08:00 WIB |

Cara mengatur:
1. Tambahkan **Units** (karyawan di unit itu otomatis ikut) atau **Users**.
2. Pilih Email Template.
3. Cek hasilnya di tab Email Preview.

![WOR Notification](images/11-config/06-wor-notification.png)

## 11.4 Master lain

| Master | Menu | Kegunaan |
|---|---|---|
| Document Hand Over | Sales › Configuration › Delivery and Pickup | PO, LOI, SPMK, Others (hanya bisa dilihat) |
| Customs Clearance Rate | Sales › Configuration › Production Cost | Tarif Bea Masuk, PPN, PPh 22 untuk material import di PC |
| Termin | Sales › Configuration › Termin | Daftar Termin 1–48 dan Retensi untuk Invoice Plan |
| Scope Of Works (Material, Type Material, Template Sales) | Sales › Configuration › Scope Of Works | Material (density, harga/kg), rumus bentuk material, template overhead/equipment/summary SF |
| Customer | Radar › Master Data › Customer | Partner dengan tanda **Is Customer**. Tanda ini wajib supaya customer bisa dipilih di Radar/PI/DI |
| Equipment | Radar › Master Data › Equipment | Unit milik customer. Wajib diisi: Tag Number, Year, Model Type, Rotation, Power, Customer, Category, Manufacturer. Nama tidak boleh sama dengan equipment lain (dicek saat membuat/mengubah; data lama yang sudah dobel tetap ada) |
| Priority, Category Radar, Method Radar, Area, Type Document Attach | Radar › Master Data / Configuration | Pilihan di Radar. Type Document Attach menentukan **jabatan PIC** setiap dokumen |

![Document Hand Over](images/11-config/09-document-hand-over.png)
![Customs Clearance Rate](images/11-config/10-customs-clearance-rate.png)
![Master Customer](images/11-config/12-master-customer.png)
![Master Equipment](images/11-config/13-master-equipment.png)

## 11.5 Menu lain di Sales

- **Contracts › Contracts LTSA**: kontrak jangka panjang (LTSA). Kontrak ini dibuat dari Radar Win dengan Type yang mengizinkan Create Contract. Ada fitur Addendum (tambah nilai/durasi) dan email pengingat 180 dan 90 hari sebelum kontrak berakhir. Saat ini belum ada Type Radar yang mengizinkan Create Contract, jadi menu ini masih kosong (lihat [Lampiran 2](lampiran-catatan-temuan.md)).
- **Contracts › Radar Resume**: hasil analisa Win/Lost.

![Contracts LTSA](images/12-lainnya/01-contracts-ltsa.png)
![Radar Resume](images/12-lainnya/02-radar-resume-list.png)

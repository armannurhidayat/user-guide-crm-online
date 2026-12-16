# Hasil Gladi Demo CRM & Sales – Server Lokal

| | |
|---|---|
| **Tanggal gladi** | 16-12-2026 |
| **Server** | http://localhost:8016, database `taka` |
| **Naskah** | [skenario-demo-crm-sales.md](skenario-demo-crm-sales.md) Babak 1–13 |
| **Cara uji** | Login sebagai user tiap peran (sandi `Demo@Taka2026`), klik tombol di layar (Playwright). Isian data kadang lewat JSON-RPC sebagai user yang sama. Admin hanya dipakai untuk persiapan data, membaca data, dan langkah yang diblokir. |
| **Bukti** | Screenshot dan PDF di `/tmp/gladi/` (nama file diawali `b1-`, `b3-`, … sesuai babak, `prn-` untuk print) |

## Arti kolom Hasil

- **Berhasil**: langkah jalan dengan login user peran itu sendiri.
- **Gagal**: user peran itu tidak bisa menjalankan langkahnya. Penyebabnya ada di kolom Catatan.
- **Dibantu admin**: langkah yang gagal lalu dijalankan admin supaya gladi bisa lanjut. Ada dua cara:
  - **admin (UI)**: login admin di layar.
  - **superuser**: admin juga diblokir (record rule *Manager sales* di PC, lihat H2), jadi langkah dijalankan lewat `odoo shell` dengan identitas user peran itu, tetapi melewati record rule. Grup stage tetap dicek, jadi hasilnya sama seperti user itu menekan tombolnya sendiri.
- **Berhasil (RPC)**: form tidak bisa dibuka di layar, tetapi tombol yang sama berhasil dipanggil lewat JSON-RPC sebagai user peran itu. Artinya hak aksesnya ada, tetapi form-nya diblokir.

## Ringkasan per babak

| Babak | Hasil | Hambatan utama |
|---|---|---|
| 1 Radar | Berhasil | Tidak ada baris RKAP lokal, jadi dipakai Create Unplan Radar |
| 2 Upload PMI | Tidak bisa dijalankan | Radar tidak punya baris Document Support (H9). Upload oleh NDT juga diblokir (H8) |
| 3 SOW | Sebagian | Galih tidak muncul di Assigned To (H1); Kukuh dan Fathurrahman tidak bisa membuka SOW (H3) |
| 4 PC | Sebagian | Linda, Fathurrahman, Devinal, dan admin tidak bisa melihat PC (H2); Nugroho tidak bisa membuka form PC (H4) |
| 5 SF | Berhasil (Create SF dibantu) | Create SF ada di form PC yang tidak bisa dibuka Nugroho (H4) |
| 6 SPH & Win | Sebagian | Print SPH berhasil; WIN ditolak (H5) |
| 7 WOR Draft | Sebagian | Chairiadi (H6) dan Fathurrahman (H7) diblokir |
| 8 WOR, Bond, Project | Sebagian | Nugroho tidak bisa membuka WOR (H10) dan Bond (H11); Kukuh tidak bisa membuka Project (H12) |
| 9 Dokumen & invoice termin 1 | Sebagian | WOR tidak punya baris dokumen (H9); NDT diblokir (H8); Nugroho via RPC; Anwar berhasil |
| 10 PI | **Berhasil penuh** | – |
| 11 DI & DO | Sebagian | Kelvin dan Kiki tidak bisa membuka DI (H13); progress task oleh Kukuh tidak bisa (H12); DO berhasil |
| 12 Monitoring | Gagal lewat menu | Menu My Dashboard disembunyikan untuk semua pemeran; menu Reporting tidak tampil (H14) |
| 13 Penutupan & Survey | Sebagian | Ika tidak bisa membuka WOR (H15); survey oleh Irine berhasil |

---

## Babak 1 – Radar

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Radar › Projection Plan, buka RKAP 2026 | Nugroho | Berhasil | Tab Planned kosong. Tab Unplanned menampilkan Radar gladi dengan State **Win** di akhir gladi |
| Radar › New, pop-up *Select Planned Opportunity* | Nugroho | Berhasil | Pop-up kosong: di DB lokal **tidak ada baris RKAP sama sekali** (0 baris) |
| Create Unplan Radar | Nugroho | Berhasil | Terbentuk **0009/RAD/1226**. Sales Manager terisi **Burhanudin**, bukan Chairiadi |
| Lengkapi form (Customer, Period, PIC, Equipment) | Nugroho | Berhasil | Area tetap kosong (panduan menyebut terisi otomatis). Period wajib diisi sebelum Save |
| SALES ACTIVITY (Visit) | Nugroho | Berhasil | Field kategori bernama *Category* (Call/Visit), tombol simpan **SAVE** |
| Tab RKS/KAK/TOR/SOW + Open DMS | Nugroho | Tidak berlaku | Tab kosong, tidak ada dokumen wajib untuk jabatan Nugroho (H9) |
| SEND TO INQUIRY | Nugroho | Berhasil | Stage Inquiry, smart button **SOW** muncul. Tab Document Support **kosong** (tidak ada PMI) |

## Babak 2 – Upload dokumen Radar

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Commercial Documents › Radar Document, cari 0009/RAD/1226 | Ezar (NDT) | Gagal | Tidak ada baris untuk Radar ini (H9). Menu terbuka, daftar hanya berisi PMI Radar lain |
| Upload PMI | Ezar | Tidak diuji di Radar | Upload di WOR Document diblokir (H8), jadi di Radar kemungkinan sama |

## Babak 3 – Scope of Work

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Draft: isi Assigned To, Confirm | Khoirul | Berhasil sebagian | **Galih tidak ada di pilihan Assigned To** (H1). Dipilih *Aisyah Friska Utami* supaya bisa lanjut. Confirm berhasil |
| Engineering SPV: Import Excel task, Confirm | Galih | Berhasil | 12 task dari `tools/demo_sow_tasks.xlsx`. Tombol CLEAR TASK baru muncul setelah ada task |
| Engineer Manager: Confirm | Khoirul | Berhasil | |
| PPIC SPV: isi Unit/Man Power/Shifts/Day/Hours, Confirm | Kukuh | Gagal → Dibantu admin (UI) | Form SOW error: *You are not allowed to access 'vit.sow_manpower'* (H3). Admin mengisi 6 task Workshop (4 orang × 1 shift × 5 hari × 8 jam = 160 jam) dan 2 task Onsite |
| B&P Manager: Confirm | **Iis** | Berhasil | Iis sudah punya grup B&P MGR, jadi P3 di naskah sudah beres |
| PSES SPV: Confirm → Done | Fathurrahman | Gagal → Dibantu admin (UI) | Error yang sama dengan Kukuh (H3) |
| GENERATE PC | Fathurrahman | Gagal → Dibantu admin (UI) | Form SOW tidak bisa dibuka (H3). Di wizard, **Linda tidak ada di pilihan Assigned To** (H1); dipilih Aisyah. Muncul konfirmasi tambahan *"Are you sure you want to create PC document from this SOW document?"* |

## Babak 4 – Production Cost

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Buka PC, isi Shop Rate, Material Local, Confirm | Linda | Gagal → Dibantu admin (superuser) | *Due to security restrictions, you are not allowed to access 'vit.production_cost'* (H2). Diisi: Shop Rate Rp 250.000/jam × 960 jam + Material Local Rp 150 jt → **Total COGS Rp 390.000.000** |
| SPV Pricing & Sales Estimator: Confirm | Fathurrahman | Gagal → Dibantu admin (superuser) | H2 |
| Sales Engineer: Confirm | Nugroho | Gagal → Dibantu admin (superuser) | Form PC error *not allowed to access 'vit.pc_labour_onsite'* (H4) |
| Manager Sales: Confirm | Chairiadi | Berhasil | Lanjut ke T&E Director sesuai batas nilai |
| T&E Director: Confirm → Done | Devinal | Gagal → Dibantu admin (superuser) | H2. Setelah Confirm, PC langsung **Done** |

Catatan: admin juga tidak bisa membuka PC ini, sehingga bantuan admin harus lewat superuser.

## Babak 5 – Selling Price Form

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| CREATE SF dari PC Done | Nugroho | Gagal → Dibantu admin (superuser) | Tombol ada di form PC yang tidak bisa dibuka Nugroho (H4). Terbentuk **0007/SF/1226** |
| Isi Final Total Selling 850 jt, SET GOAL | Nugroho | Berhasil | Field **Include PPN** wajib dipilih dulu (Save ditolak *Invalid fields: Include Ppn*). Hasil: Final Total Selling Rp 850 jt, Final Margin **54,12%** |
| Tab Marketing Summary Worksheet | Nugroho | Berhasil | |
| Confirm (Draft → Manager Sales) | Nugroho | Berhasil | |
| Manager Sales: Confirm | Chairiadi | Berhasil | Lanjut ke S&M Director |
| S&M Director: Confirm → Done | Ramadhani | Berhasil | Langsung Done |
| SEND TO QUOTATION | Nugroho | Berhasil | Radar pindah ke Quotation |
| Print SF | Nugroho | Berhasil | `prn-sf-SF - 0007_SF_1226.pdf` |

## Babak 6 – Quotation, SPH & Win

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| PRINT SPH, Save & Print Preview | Nugroho | Berhasil | **003/SPH/1226**. Tab *Scope Of Work* **kosong dan wajib**, harus diketik manual (panduan menyebut terisi dari task SOW). Attn terisi otomatis dari PIC Contact |
| WIN | Nugroho | Gagal → Dibantu admin (superuser) | *You are not allowed to modify 'Unplanned Opportunity Line'* (H5). Admin (UI) juga gagal karena H2 |
| Create Analysis (Reason Win), GENERATE | Nugroho | Dibantu admin (superuser) | Radar Analysis **007/RA/1226** |
| Radar Win, smart button WOR Draft | Nugroho | Berhasil | Smart button SOW, PC, SF, WOR Draft tampil |

## Babak 7 – WOR Draft

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Isi PO/SPK, tanggal, Invoice Plan 3 termin, Confirm | Nugroho | Berhasil | WOR Draft **26155**. Tanggal, durasi, harga terisi dari Radar/SF. Memilih *Termin* menimpa Description dengan nama termin |
| Manager Approval: Confirm | Chairiadi | Gagal → Dibantu admin (UI) | Tombol CONFIRM dan CORRECTION tampil, tetapi Confirm ditolak: *You are not allowed to modify 'vit.wor_request'* (H6) |
| Budgeting: Confirm | Fathurrahman | Gagal → Dibantu admin (UI) | Form tidak bisa dibuka: *not allowed to access 'vit.type_radar'* (H7). Setelah Confirm terbentuk WOR **26155**, Project **26155**, Budget **BUDGET 26155** |
| Print › WOR Draft | Nugroho | Berhasil | `prn-wordraft-WOR Draft - 26155.pdf` |
| Email [WOR Baru] di chatter | – | Berhasil | Tercatat di chatter. Email berstatus *outgoing* karena DB lokal dinetralkan (mail server *neutralization - disable emails*). Tidak ada error, tidak ada perubahan konfigurasi email |

## Babak 8 – WOR, Bond & Project

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Sales › WOR › WOR, buka 26155 | Nugroho | Gagal | Daftar tampil, tetapi form error *not allowed to access 'project.task'* (H10) |
| CREATE PERFORMANCE BOND | Nugroho | Berhasil (RPC) | Bond **0010/BG-SM/1226** |
| Isi Bond Draft + lampiran, Confirm | Nugroho | Gagal → Dibantu admin (UI) | Nugroho tidak bisa membuka Bond miliknya: *not allowed to access 'Surat Jaminan'* (H11) |
| Bond Manager: Confirm | Chairiadi | Berhasil | |
| Bond Verificator: Confirm → Done | Anwar | Berhasil | Di Done muncul tombol **CREATE BG** |
| Print Bond | Anwar | Berhasil | `prn-bond.png` |
| Project: Confirm ke In Progress | Kukuh | Gagal → Dibantu admin (superuser) | Form Project error *not allowed to access 'project.project.attachment_files'* (H12). Admin (UI) juga gagal karena H2. Stage awal Project bernama **To Do**, bukan *No Start*. WOR otomatis In Progress |

## Babak 9 – Dokumen & penagihan termin 1

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| (Persiapan) Baris Document Support di WOR | admin | Persiapan data | WOR tidak punya baris dokumen sama sekali (H9). Admin menambah baris **As Received Report (ARR)** (PIC NDT Inspector) |
| Commercial Documents › WOR Document, cari 26155 | Ezar | Berhasil | Baris ARR tampil dengan tombol Upload |
| Upload | Ezar | Gagal → Dibantu admin (UI) | *not allowed to access 'vit.type_document_attach'* (H8) |
| INVOICE termin 1, pilih dokumen, OK | Nugroho | Berhasil (RPC) | Form WOR tidak bisa dibuka (H10). Lewat RPC: wizard menawarkan ARR, termin terjadwal |
| Schedule Invoice › Action › Create Invoice | Anwar | Berhasil | Invoice Draft Rp 255 jt (belum bernomor, ID 59949). Termin 1 = Invoiced |

## Babak 10 – Pick up Instruction

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Instruction › PI › New, isi, lampiran, Save, Confirm | Nugroho | Berhasil | **008/PI/1226**. Pilihan WOR hanya 26155 |
| Approve: Confirm | Kelvin | Berhasil | |
| Logistic Approval: PIC Logistic + Logistic Note, Confirm | Kiki | Berhasil | |
| In Progress: attachment, Confirm → Done | Kiki | Berhasil | Lampiran dari Draft sudah dihitung |
| Print PI | Nugroho | Berhasil | `prn-pi.png` |

## Babak 11 – Eksekusi selesai, DI & DO

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| Isi progress task sampai 100%, Confirm Project → Done | Kukuh | Gagal → Dibantu admin (superuser) | Kukuh tidak bisa melihat task (record rule task) dan form Project (H12). Progress diisi lewat catatan kerja (task history) 100%. WOR otomatis **Finished** |
| DI › New, lampiran, Detail Lines, Confirm | Nugroho | Berhasil | **009/DI/1226**. No. Jobs menampilkan 26155. Kolom baris: Code, Product, Desc, Qty, UoM (tidak ada pilihan produk) |
| DI Approve: Confirm | Kelvin | Gagal → Dibantu admin (UI) | *not allowed to access 'Delivery Instruction Lines' (vit.di.line)* (H13) |
| DI Logistic Approval: Confirm | Kiki | Gagal → Dibantu admin (UI) | H13. DO **0009/DO/1226** terbentuk, Expected Arrival 22-12-2026 (= ETA DI) |
| Approve DO 2× sampai Done | Kiki | Berhasil | |
| DI In Progress → Done | Kiki | Gagal → Dibantu admin (UI) | H13 |
| Print DI, Print DO | Nugroho, Kiki | Berhasil | `prn-di-…pdf`, `prn-do-…pdf` |

## Babak 12 – Monitoring

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| My Dashboard › Dashboard WOR | Nugroho | Gagal | Aplikasi **My Dashboard tidak tampil** (H14). Kalau dibuka lewat URL (`#action=2001`), dashboard tampil normal dengan data Nugroho saja |
| Dashboard WOR semua Sales | Ramadhani | Gagal | Sama (H14). Lewat URL tampil semua Sales |
| Sales › Reporting › WOR By Salesman | Nugroho, Ramadhani | Gagal | Menu Reporting tidak tampil (H14) |

## Babak 13 – Penutupan job & Customer Survey

| Langkah | Login | Hasil | Catatan |
|---|---|---|---|
| INVOICE termin 2 dan 3 | Nugroho | Berhasil (RPC) | H10 |
| Create Invoice termin 2+3 (digabung) | Anwar | Berhasil | Invoice Draft Rp 595 jt (ID 59950). Total tertagih 100% |
| WOR Completed, lalu Closed | Ika | Gagal → Dibantu admin (UI) | Form WOR error *not allowed to access 'vit.sow'* (H15). Closed diterima walaupun kedua invoice masih **Draft** |
| Customer Survey › New, isi, Save, Confirm | Irine | Berhasil | **001/CS/1226**, pilihan WOR hanya 26155. Field nama responden bernama *Name* (teknisnya `attn`). Hasil Average: *Satisfied* |
| Customer Survey Dashboard | Irine | Gagal | Menu ini **tidak ada** di DB lokal |

---

## Nomor dokumen yang terbentuk

| Dokumen | Nomor | Status akhir | Catatan |
|---|---|---|---|
| Radar | 0009/RAD/1226 (id 77) | Win | Unplan Radar, RKAP 2026 |
| SOW | 0013/SOW/1226 (id 94) | Done | Assigned To: Aisyah Friska Utami |
| PC | 0012/PC/1226 (id 101) | Done | COGS Rp 390.000.000 |
| SF | 0007/SF/1226 (id 48) | Done | Rp 850.000.000, margin 54,12% |
| SPH | 003/SPH/1226 | – | |
| Radar Analysis | 007/RA/1226 | – | Reason Win: Quality |
| WOR Draft / WOR | 26155 (WOR Draft id 4990, WOR id 1492) | Done / **Closed** | |
| Project | 26155 (id 1383) | Done | |
| Budget | BUDGET 26155 | – | |
| Bond | 0010/BG-SM/1226 (id 22) | Done | Performance Bond Rp 42,5 jt |
| Invoice termin 1 | Draft, ID 59949 | Draft | Rp 255 jt |
| Invoice termin 2+3 | Draft, ID 59950 | Draft | Rp 595 jt |
| PI | 008/PI/1226 (id 26) | Done | |
| DI / DO | 009/DI/1226 (id 52) / 0009/DO/1226 (id 23) | Done / Done | |
| Customer Survey | 001/CS/1226 (id 1) | Done | |

---

## Daftar hambatan (penyebab dan saran)

Hambatan di bawah tidak diperbaiki saat gladi (sesuai aturan: tidak mengubah hak akses, grup, stage, rule, atau kode).

| # | Hambatan | Siapa yang kena | Penyebab | Saran perbaikan |
|---|---|---|---|---|
| H1 | Galih tidak ada di *Assigned To* SOW. Linda tidak ada di *Assigned To* Generate PC | Khoirul, Fathurrahman | Di DB lokal field **Assignment Type** (Settings › Users) Galih, Linda, dan Fathurrahman masih kosong. Hanya Aan Sopian, Administrator, dan Aisyah yang bernilai *Both* | Isi Assignment Type: Galih = SOW, Linda = PC, Fathurrahman = PC (persiapan D5a). Saat gladi, admin mencoba mengisinya, tetapi perubahan data user tersebut ditolak izin sesi, jadi tidak dilakukan |
| H2 | PC tidak bisa dibuka: *Due to security restrictions … 'vit.production_cost'* | Linda, Fathurrahman, Devinal (dan semua user di luar departemen *Sales Area*, termasuk admin). Juga menggagalkan Win, Confirm Project, dan aksi lain yang membaca PC | Record rule **"Manager sales"** (id 419) di model `vit.production_cost`, domain `[('department_id','=',user.department_id.id)]`, **tanpa grup** sehingga berlaku global untuk semua user. Rule ini dibuat manual 15-12-2025 oleh admin, tidak ada di kode | Isi grup rule ini (mis. *Sales PC Module / Manager*), atau nonaktifkan. Cek juga apakah rule yang sama ada di server dev |
| H3 | Form SOW error *not allowed to access 'vit.sow_manpower'* | Kukuh (PPIC SPV), Fathurrahman (PSES SPV) | Grup *Engineering Scope of Work Module / PPIC Spv* dan */ Spv Pricing & Sales Estimator* tidak punya hak baca `vit.sow_manpower` (ACL hanya untuk SOW User/Manager/Settings) | Tambah ACL baca `vit.sow_manpower` dan `vit.sow_manpower_summary` untuk kedua grup (di `vit_eng_sow_add/security/ir.model.access.csv`), atau beri mereka grup *Engineering Scope of Work Module / User* |
| H4 | Form PC error *not allowed to access 'vit.pc_labour_onsite'* | Nugroho (Sales Engineer) | Grup *Sales PC Module / Sales Engineer* dan *Sales Radar PC Module / Sales Engineer* tidak punya ACL baca baris PC. Akibatnya stage *Sales Engineer* PC dan tombol CREATE SF tidak bisa dipakai | Tambah ACL baca untuk model baris PC (labour onsite/workshop, material, dll.) ke grup Sales Engineer, atau beri *Sales Radar Module / User* |
| H5 | WIN ditolak: *not allowed to modify 'Unplanned Opportunity Line'* | Nugroho (semua Sales Engineer) | `vit_sales_projection_radar/model/radar.py` `_sync_unplan_line_from_radar` / `_sync_projection_line_from_radar` menulis baris RKAP tanpa `sudo()`. Sales Engineer hanya punya *RKAP / User* (baca). Berlaku juga untuk Lost dan Postponed | Ubah kode menjadi `rec.unplan_line_id.sudo().write(...)` dan `rec.projection_line_id.sudo().write(...)` |
| H6 | Confirm Manager Approval WOR Draft ditolak: *not allowed to modify 'vit.wor_request'* | Chairiadi | Chairiadi hanya punya *Sales WOR Request Module / User*. Hak ubah butuh */ Manager* | Beri Chairiadi (dan Manager Sales lain) grup *Sales WOR Request Module / Manager* |
| H7 | Form WOR Draft error *not allowed to access 'vit.type_radar'* | Fathurrahman | Fathurrahman tidak punya *Sales Contract Module / User* | Beri grup *Sales Contract Module / User*, atau ACL baca `vit.type_radar` untuk grup PSES SPV |
| H8 | Upload di WOR Document error *not allowed to access 'vit.type_document_attach'* | Ezar (NDT), kemungkinan semua PIC dokumen non-Sales | ACL `vit.type_document_attach` hanya untuk grup *Sales Radar Module* | Tambah ACL baca untuk grup yang dipakai PIC dokumen, atau baca master itu dengan `sudo()` di aksi Upload |
| H9 | Radar dan WOR tidak punya baris Document Support / RKS. PMI tidak diwajibkan | Alur Babak 2 dan 9 | Baris dokumen hanya dibuat untuk tipe dokumen yang **Job**-nya sama dengan jabatan Sales (`_sync_sales_documents`, `_get_sales_document_types`). Jabatan Nugroho (*Independent Service Area 2 Sales Engineer*) tidak terdaftar di master *Type Document Attach*. Onchange tanggal Radar yang membuat semua dokumen tidak jalan karena Radar dibuat dari wizard. Radar admin punya PMI karena jabatan admin = *NDT Inspector* | Putuskan aturan bisnisnya: dokumen mana wajib untuk Radar/WOR. Atur master *Type Document Attach* (atau ubah logika supaya PIC berbeda dari jabatan Sales). Samakan dengan dev |
| H10 | Form WOR error *not allowed to access 'project.task'* | Nugroho | Record rule global *Task: sendiri / unit / department / semua* (id 516) di `project.task`. Form WOR menampilkan task di tab Schedule | Baca task di tab Schedule dengan `sudo()`/field compute, atau tambah cabang rule untuk task yang WOR-nya milik user (`sale_order_id.sales_id = user`) |
| H11 | Nugroho tidak bisa membuka Bond miliknya | Nugroho | Rule *Sales Editor* = `user_id_applicant = user`. Bond dibuat dari `rec.user_id` WOR, dan WOR dibuat dengan `sudo()` sehingga `user_id` = OdooBot (id 1). WOR lama 26154 juga sama | Isi `user_id_applicant` dari `sales_id` WOR (bukan `user_id`), atau isi `user_id` WOR = Sales saat WOR dibuat |
| H12 | Form Project error *not allowed to access 'project.project.attachment_files'*; task tidak terlihat | Kukuh | Kukuh tidak punya grup *Project Attachment*. Rule task (id 516) hanya membuka task untuk assignee, SPV unit, atau manager departemen | Beri grup *Project Attachment* (atau ACL baca). Tentukan siapa yang mengisi progress task saat demo (teknisi/assignee) |
| H13 | Form DI error *not allowed to access 'vit.di.line'* | Kelvin, Kiki | Grup *Sales Delivery Instruction (DI) Module / SPV Logistik* tidak punya ACL `vit.di.line` | Tambah ACL baca `vit.di.line` untuk grup SPV Logistik DI |
| H14 | Aplikasi My Dashboard tidak tampil; menu Sales › Reporting tidak tampil | Semua pemeran yang dicek (Nugroho, Chairiadi, Ramadhani, Andi, Irine, Tiara, Ika, Anwar) | My Dashboard ada di daftar **Hide Menu** (field `menu_ids`, modul *hide_any_menu*) di setiap user. Induk menu *Sales › Reporting* butuh grup *Sales / Administrator* | Keluarkan *My Dashboard* dari Hide Menu pemeran yang perlu. Untuk WOR By Salesman: pindahkan menu atau beri grup yang sesuai |
| H15 | Form WOR error *not allowed to access 'vit.sow'* | Ika (Commercial) | Ika tidak punya grup SOW yang bisa membaca `vit.sow` | ACL baca `vit.sow` untuk grup Commercial, atau baca SOW di form WOR dengan `sudo()` |

Catatan email: email *[WOR Baru]* tersimpan di antrean dengan status *outgoing*. DB lokal memakai mail server *neutralization - disable emails*, jadi email memang tidak dikirim. Tidak ada langkah yang gagal karena email, dan konfigurasi email tidak diubah.

## Perbedaan naskah/user guide dengan layar lokal

| # | Bagian | Naskah / user guide | Yang tampil di lokal |
|---|---|---|---|
| S1 | Persiapan D1, Babak 1 | Nugroho punya baris RKAP tanpa Radar | DB lokal tidak punya baris RKAP sama sekali. Hanya Create Unplan Radar yang bisa dipakai |
| S2 | Persiapan D5a | Assignment Type Galih/Linda/Fathurrahman sudah terisi | Di lokal masih kosong (H1) |
| S3 | Persiapan P3, tabel Pemeran | Pakai Bangun untuk B&P Manager | Iis sudah punya B&P MGR dan berhasil Confirm. Naskah bisa diganti ke Iis |
| S4 | Babak 1 langkah 5–6, Babak 2, Bab 1.4 | Wajib upload RKS lewat Open DMS; PMI wajib sebelum SPH dan Win | Untuk Radar Nugroho, tab RKS dan Document Support kosong. Tidak ada dokumen wajib, Check Attachment tidak muncul (H9) |
| S5 | Bab 1.2 langkah 4 | Area dan PIC Contact terisi otomatis | Area tetap kosong; PIC Contact dipilih manual |
| S6 | Bab 1.5 | Change Sales wewenang Manager Sales | Nugroho juga melihat tombol CHANGE SALES (punya grup *Sales Radar Module / Manager*). Chairiadi tidak punya grup itu |
| S7 | Babak 1 langkah 3 | Isian Customer, Closing Date, OE Value | Field **Period** (From–To) wajib di form Radar. Kalau kosong di wizard, Save Radar ditolak |
| S8 | Bab 2.1 tabel stage SOW | Draft oleh Engineer; Engineering SPV hanya admin | Lokal sama dengan naskah dev: Draft oleh Engineer Manager (Khoirul), Engineering SPV oleh Engineer (Galih). Bab 2.1 perlu disesuaikan |
| S9 | Babak 3, Bab 2.1 | – | Generate PC punya dialog konfirmasi tambahan sebelum PC dibuat |
| S10 | Babak 5 | Isi Final Total Selling, SET GOAL | **Include PPN** wajib dipilih dulu, kalau tidak Save ditolak. Perlu ditambahkan di naskah |
| S11 | Bab 1.4 Print SPH | Scope of Work terisi otomatis dari task SOW | Tab Scope Of Work kosong dan wajib diisi manual |
| S12 | Babak 8 langkah 5, Bab 4 | Project *No Start* → In Progress | Stage awal Project di lokal bernama **To Do** |
| S13 | Bab 5 | Stage Manager Bond dicek grup *Sales Radar Module / Manager* | Chairiadi tidak punya grup itu tetapi tetap bisa Confirm. Tombol CONFIRM/RESET TO DRAFT/CANCEL juga tampil untuk Chairiadi di stage Verificator |
| S14 | Bab 4 Menutup WOR | Closed butuh tertagih 100% | Invoice yang masih **Draft** sudah dihitung. WOR bisa Closed walaupun belum ada invoice yang di-post |
| S15 | Bab 8 | Field Category/Goods Receipt di DI; baris detail berisi Product | Form DI lokal tidak punya Category/Goods Receipt. Baris detail diketik (Code, Product sebagai teks, Desc, Qty, UoM) |
| S16 | Babak 13, Bab 14 | Customer Survey Dashboard; field responden *Name* | Menu Customer Survey Dashboard tidak ada di lokal |
| S17 | Daftar WOR | – | Kolom *By %* WOR 26155 tampil **-100,00** saat belum ada invoice |
| S18 | Babak 12 | My Dashboard dan Sales › Reporting | Tidak tampil untuk pemeran (H14) |
| S19 | Babak 7 | Grup approval berjalan dengan B3 | Chairiadi melihat tombol CONFIRM di Manager Approval, tetapi ditolak saat menyimpan (H6). Perbaikan B3 (grup stage) saja belum cukup tanpa hak ubah model |

## Langkah yang dijalankan admin (ringkas)

- **Persiapan data:** menambah baris dokumen ARR ke WOR 26155. Mencoba mengisi Assignment Type Galih/Linda/Fathurrahman, tetapi ditolak, jadi tidak dilakukan.
- **Admin (UI):** isi jam PPIC + Confirm SOW (PPIC SPV, PSES SPV), Generate PC, Confirm WOR Draft (Manager Approval, Budgeting), isi + Confirm Bond Draft, upload ARR, Confirm DI (Approve, Logistic Approval, In Progress → Done), WOR Completed dan Closed.
- **Superuser (odoo shell, identitas user peran):** PC (Linda isi + Confirm, Fathurrahman, Nugroho, Devinal), Create SF (Nugroho), Win + Create Analysis (Nugroho), Project To Do → In Progress dan → Done (Kukuh), catatan kerja task 100%.

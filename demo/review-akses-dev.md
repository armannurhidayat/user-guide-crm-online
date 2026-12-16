# Review Akses User Server Dev vs Matriks

Server **https://taka.vitraining.com**, database `taka.vitraining.com3`, dicek 15-12-2026. Review dilakukan dengan membaca data saja; perbaikan B1–B5 kemudian diterapkan atas persetujuan (lihat *Status perbaikan*). Pembanding: **Akess All User.xlsx**, tab *User Radar & Sales* (23 user), serta grup stage, hak akses model, record rule, dan wizard yang dipakai di [Skenario Demo](skenario-demo-crm-sales.md).

## Ringkasan

- Ke-23 user ada dan aktif; semuanya sudah mengisi signature di Preferences.
- **20 dari 23 user** punya hak yang berbeda dengan matriks (65 selisih). Sebagian besar berupa hak **lebih** yang sama untuk ketujuh Sales Engineer.
- **6 hambatan** membuat skenario demo tidak bisa berjalan penuh dengan user sesuai peran. **B1–B5 sudah diperbaiki di dev** (15-12-2026); B6 diatasi dengan memakai Bangun Adi Wibowo saat demo.

## Hambatan skenario demo

| # | Langkah demo | Masalah di dev | Bukti | Usulan perbaikan |
|---|---|---|---|---|
| B1 | Babak 1: Sales Engineer klik **Radar › New** (pop-up RKAP) atau **Create Unplan Radar** | Grup *Sales Projection Planning (RKAP) / User* hanya dimiliki Aisyah di antara 7 Sales Engineer. Tanpa grup ini Nugroho dkk. tidak punya hak baca `vit.projection_plan_line` dan hak buat wizard Unplan. | ACL `vit.projection_plan_line`: hanya RKAP User/Manager/Settings. | Beri ketujuh Sales Engineer grup *Sales Projection Planning (RKAP) / User*. |
| B2 | Babak 5: Manager Sales approve **SF** | Rule *Manager Sales SF* memakai `department_id in user.department_ids`. Departemen SF = departemen Sales (*Sales Area*), sedangkan *Allowed Departments* Chairiadi = Independent Service Area 1, Burhanudin = Independent Service Area 2. SF tim tidak terlihat sehingga tidak bisa di-approve. | `vit.sf.department_id` related ke `sales_id.department_id` (Sales Area). | Tambahkan *Sales Area* ke *Allowed Departments* ketiga Manager Sales, atau ubah rule ke `user.department_id`. |
| B3 | Babak 7: Manager Sales approve **WOR Draft** (Manager Approval) | Stage mengecek grup *Sales Radar Module / Manager*; tidak dimiliki Manager Sales. | Konfigurasi WOR Request Stage. | Ubah grup stage Manager Approval (dan Done) ke *Sales SF Module / Manager*, atau beri Manager Sales grup *Sales Radar Module / Manager*. |
| B4 | Babak 3: PSES SPV klik **Generate PC** | Wizard `vit.generate_pc_wizard` hanya boleh dibuat grup *Engineering Scope of Work Module / Manager* atau *Settings*; Fathurrahman tidak memilikinya. | ACL wizard. | Tambahkan hak akses wizard untuk grup *Engineering Scope of Work Module / Spv Pricing & Sales Estimator* (sebaiknya lewat kode `ir.model.access.csv`; di dev bisa lewat Settings › Technical › Access Rights). |
| B5 | Babak 8: Project **No Start → In Progress** | Stage Project *No Start* hanya bergrup *Administration / Access Rights*. | Konfigurasi Project Stage. | Tambahkan grup operasional (mis. *Project / User*) ke stage No Start. |
| B6 | Babak 3: approval **B&P Manager** | Matriks: Iis Irma Lisnawati; di dev grup *B&P MGR* dimiliki Bangun Adi Wibowo. | Grup B&P MGR. | Beri Iis grup *B&P MGR* (dan konfirmasi peran Bangun), atau pakai Bangun saat demo. |

Catatan tambahan (bukan penghambat bila diantisipasi):
- Dashboard Radar/WOR kemungkinan error untuk grup *Sales SF Module / Manager* (temuan A5, kode sama dengan database lokal tempat error ini terbukti). Demokan dashboard sebagai Sales Engineer atau Director S&M.
- Tombol **Create SF** di PC hanya untuk grup *Sales PC Module / User* (Estimator), bukan Sales Engineer. Skenario demo memakai Linda untuk langkah ini.
- Stage PC **Sales Engineer** wajib di-Confirm Sales Engineer walaupun matriks PC = R (temuan A2).

## Status perbaikan di server dev (15-12-2026)

| # | Perubahan | Dicek sesudahnya | Cara mengembalikan |
|---|---|---|---|
| B1 | Grup *Sales Projection Planning (RKAP) / User* ditambahkan ke Arianti, Christophorus, Ezra, Nugroho, Nurhafni, Zharfan (Aisyah sudah punya) | Nugroho bisa membaca baris RKAP dan membuat wizard Create Unplan Radar | Cabut grup itu dari keenam user |
| B2 | *Sales Area* ditambahkan ke *Allowed Departments* Burhanudin (sebelumnya: Independent Service Area 2), Chairiadi (Independent Service Area 1), Ricky (kosong) | Rule *Manager Sales SF* kini mencakup 32 SF departemen Sales Area | Hapus *Sales Area* dari Allowed Departments ketiganya |
| B3 | WOR Request Stage *Manager Approval*: grup *Sales Radar Module / Manager* diganti *Sales SF Module / Manager*; stage *Done*: *Sales SF Module / Manager* ditambahkan | Chairiadi punya grup stage; Nugroho tidak lagi | Kembalikan grup stage ke *Administration / Access Rights* + *Sales Radar Module / Manager* |
| B4 | Access Rights baru `access_spv_pses_vit_generate_pc_wizard` (model `vit.generate_pc_wizard`, grup *Engineering Scope of Work Module / Spv Pricing & Sales Estimator*, baca/ubah/buat/hapus) | Fathurrahman bisa membuat wizard Generate PC | Hapus record Access Rights tersebut (Settings › Technical › Access Rights) |
| B5 | Project Stage *No Start*: grup *Project / User* ditambahkan | Kukuh punya grup stage | Hapus *Project / User* dari stage *No Start* |

Perubahan ini hanya di database dev. Supaya ikut ke produksi, B3–B5 sebaiknya dijadikan data/kode modul (stage data, `ir.model.access.csv`) dan B1–B2 dimasukkan ke prosedur pembuatan user.

## Selisih akses per user (semua modul)

Kolom *Sistem* adalah kemampuan efektif dari grup user: **C** buat, **E** ubah, **A(…)** approve di stage tertentu, **M** hak Radar Manager (Change Sales, approve WOR Draft, lihat semua Radar), **R** baca.

| User | Modul | Matriks | Sistem |
|---|---|---|---|
| Aisyah Friska Utami | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Aisyah Friska Utami | SOW | R | E(write all SOW) |
| Aisyah Friska Utami | PC | R | A(stage Sales Engineer) |
| Aisyah Friska Utami | WOR Draft | C | C, A(Manager Approval) |
| Aisyah Friska Utami | Customer Survey | R | C |
| Andi Purnomo | WOR | R | E |
| Andi Purnomo | Bond | - | A(Manager) |
| Arianti Ramadhani | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Arianti Ramadhani | SOW | R | E(write all SOW) |
| Arianti Ramadhani | PC | R | A(stage Sales Engineer) |
| Arianti Ramadhani | WOR Draft | C | C, A(Manager Approval) |
| Arianti Ramadhani | Customer Survey | R | C |
| Burhanudin | SOW | R | A&E(PSES), E(write all SOW) |
| Burhanudin | WOR Draft | A | R |
| Burhanudin | WOR | R | E |
| Chairiadi | SOW | R | A&E(PSES), E(write all SOW) |
| Chairiadi | WOR Draft | A | R |
| Chairiadi | WOR | R | E |
| Christophorus Chrisangga Endrodyasmoko | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Christophorus Chrisangga Endrodyasmoko | SOW | R | E(write all SOW) |
| Christophorus Chrisangga Endrodyasmoko | PC | R | A(stage Sales Engineer) |
| Christophorus Chrisangga Endrodyasmoko | WOR Draft | C | C, A(Manager Approval) |
| Christophorus Chrisangga Endrodyasmoko | Customer Survey | R | C |
| Devinal Afrizal | WOR | R | E |
| Devinal Afrizal | Bond | - | A(Manager) |
| Ezra Fenito Santosa | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Ezra Fenito Santosa | SOW | R | E(write all SOW) |
| Ezra Fenito Santosa | PC | R | A(stage Sales Engineer) |
| Ezra Fenito Santosa | WOR Draft | C | C, A(Manager Approval) |
| Ezra Fenito Santosa | Customer Survey | R | C |
| Fathurrahman Santosa | PC | C | A(PSES SPV) |
| Fathurrahman Santosa | WOR Draft | - | A(Budgeting) |
| Fathurrahman Santosa | WOR | - | E |
| Iis Irma Lisnawati | SOW | A | E(write all SOW) |
| Iis Irma Lisnawati | WOR | - | E |
| Iis Irma Lisnawati | Bond | - | C |
| Irine Kartika Kristi | WOR | R | E |
| Irine Kartika Kristi | Bond | R | C |
| Khoirul Manun | WOR | - | E |
| Kukuh Yulianto | Bond | - | C |
| Kukuh Yulianto | Instruction | - | A(SPV Logistik) |
| Linda Purnamasari | PC | C | C, A(Manager <250jt) |
| Linda Purnamasari | WOR | - | E |
| Linda Purnamasari | Bond | - | A(Manager) |
| Nugroho Tri Mukti | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Nugroho Tri Mukti | SOW | R | E(write all SOW) |
| Nugroho Tri Mukti | PC | R | A(stage Sales Engineer) |
| Nugroho Tri Mukti | WOR Draft | C | C, A(Manager Approval) |
| Nugroho Tri Mukti | Customer Survey | R | C |
| Nurhafni Simatupang | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Nurhafni Simatupang | SOW | R | E(write all SOW) |
| Nurhafni Simatupang | PC | R | A(stage Sales Engineer) |
| Nurhafni Simatupang | WOR Draft | C | C, A(Manager Approval) |
| Nurhafni Simatupang | Customer Survey | R | C |
| Ramadhani Zulfianto | WOR | R | E |
| Ricky Tonny Nirwanto | SOW | R | A&E(PSES), E(write all SOW) |
| Ricky Tonny Nirwanto | WOR Draft | A | R |
| Ricky Tonny Nirwanto | WOR | R | E |
| Tiara Adam Mulyani | WOR | R | E |
| Tiara Adam Mulyani | Customer Survey | C | R |
| Zharfan Firas | RADAR | C | C, M(ChangeSales/approve WOR Draft) |
| Zharfan Firas | SOW | R | E(write all SOW) |
| Zharfan Firas | PC | R | A(stage Sales Engineer) |
| Zharfan Firas | WOR Draft | C | C, A(Manager Approval) |
| Zharfan Firas | Customer Survey | R | C |

### Pola utama

| Pola | User | Usulan |
|---|---|---|
| Sales Engineer punya *Sales Radar Module / Manager*, *Engineering Scope of Work Module / Manager*, *Sales Customer Survey Module / Manager* | Aisyah, Arianti, Christophorus, Ezra, Nugroho, Nurhafni, Zharfan | Setelah B3, approval WOR Draft sudah pindah ke Manager Sales; grup-grup ini bisa dicabut sesuai matriks |
| Manager Sales tidak bisa approve WOR Draft tetapi bisa Confirm SOW di stage PSES SPV | Burhanudin, Chairiadi, Ricky | B3; cabut *Spv Pricing & Sales Estimator* SOW bila sesuai matriks |
| Direksi dan Linda bisa approve Bond karena stage Bond Manager memakai grup *Sales PC Module / Manager* | Andi, Devinal, Linda | Ubah grup stage Bond Manager ke *Sales SF Module / Manager*; cabut *Sales PC Module / Manager* dari Linda |
| Hak ubah WOR dari grup *Sales / User* | Direksi, Engineering, Sales Support | Grup ini juga membuka menu Sales; cukup diterima atau diganti grup baca |
| Customer Survey | Tiara (perlu C), Aisyah dkk. (cukup R) | Beri Tiara *Sales Customer Survey Module / Manager*; cabut dari Sales Engineer |
| PC | Fathurrahman (perlu C: *Sales PC Module / User*), Linda (cabut *Manager*) | Sesuaikan |

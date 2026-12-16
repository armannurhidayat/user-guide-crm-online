# Akses User untuk Demo di Server Lokal

Server lokal **http://localhost:8016**, database `taka`. Pada 16-12-2026 akses user di server ini disamakan dengan matriks **Akess All User.xlsx** (tab *User Radar & Sales*) supaya demo CRM & Sales bisa dijalankan dengan login setiap peran.

> Kata sandi demo tidak ditulis di dokumen ini. Semua user di bawah memakai satu kata sandi demo yang sama, yang dibagikan terpisah. Kata sandi ini hanya berlaku di database lokal.

## User yang bisa login

**23 user dari matriks:** Aisyah Friska Utami, Andi Purnomo, Angga Yoga Pratama, Arianti Ramadhani, Burhanudin, Chairiadi, Christophorus Chrisangga Endrodyasmoko, Devinal Afrizal, Ezra Fenito Santosa, Fathurrahman Santosa, Galih Putu Hasbari, Iis Irma Lisnawati, Irine Kartika Kristi, Khoirul Manun, Kukuh Yulianto, Linda Purnamasari, Mohammad Arian Rahmatullah, Nugroho Tri Mukti, Nurhafni Simatupang, Ramadhani Zulfianto, Ricky Tonny Nirwanto, Tiara Adam Mulyani, Zharfan Firas. Login memakai email di kolom *Login* file matriks.

**6 user pendukung** (peran di luar tab *User Radar & Sales*):

| Peran | Nama | Login |
|---|---|---|
| WH Chief | Kelvin Aji Saputro | `kelvin@taka.co.id` |
| SPV Logistik | Kiki Kurniawan | `kiki@taka.co.id` |
| Finance / Verifikasi | Anwar Setiawan | `anwar.setiawan@taka.co.id` |
| Commercial | Ika Susilowati | `ika.susilowati@taka.co.id` |
| B&P Manager (cadangan) | Bangun Adi Wibowo | `bangun.adi@taka.co.id` |
| PIC Dokumen (NDT Inspector) | M Ezar Setiawan | `ndt@taka.co.id` |

Login ke-29 user sudah dicoba dan semuanya berhasil.

## Perubahan grup user

| User | Ditambah | Dicabut | Alasan (matriks) |
|---|---|---|---|
| 7 Sales Engineer (Aisyah, Arianti, Christophorus, Ezra, Nugroho, Nurhafni, Zharfan) | *Sales Projection Planning (RKAP) / User* (yang belum punya), dan dipastikan punya *Sales Radar Module / Editor*, *Sales SF Module / User*, *Sales Bank Guarantee Module / Editor*, *Sales Customer Survey Module / User* | *Sales Radar Module / User*, *Sales Customer Survey Module / Manager* | Radar **C** (butuh RKAP untuk Radar › New); Customer Survey **R** |
| Burhanudin, Chairiadi, Ricky (Manager Sales) | Dipastikan punya *Sales SF Module / Manager*, *Sales PC Module / Manager*, *Sales Customer Survey Module / User*; *Sales Area* di **Allowed Departments** | *Engineering Scope of Work Module / Spv Pricing & Sales Estimator*, grup PI/DI | SOW **R**, Instruction **-**; Sales Area agar SF tim terlihat |
| Iis Irma Lisnawati (B&P Manager) | *Engineering Scope of Work Module / B&P MGR* | *Sales Bank Guarantee Module / User* dan *Editor*, *Sales Pickup Instruction (PI) Module / User* | SOW **A**, Bond **-**, Instruction **-** |
| Tiara Adam Mulyani (Sales Support Staff) | *Sales Customer Survey Module / Manager* | – | Customer Survey **C** |
| Fathurrahman Santosa (PSES SPV) | *Sales PC Module / User* | – | PC **C** |
| Linda Purnamasari (Estimator) | – | *Sales PC Module / Manager* | PC **C** (tidak approve) |
| Irine Kartika Kristi (Sales Support SPV) | – | *Sales Bank Guarantee Module / User* dan *Editor* | Bond **R** (tetap bisa melihat lewat *Sales Radar Module / Viewer*) |
| Kukuh Yulianto (PPIC SPV) | – | *Sales Bank Guarantee Module / User* dan *Editor* | Bond **-** |
| Ramadhani Zulfianto (Director S&M) | – | *Sales SF Module / Manager* (tidak bisa dicabut, lihat catatan) | SF **A** di stage S&M Director |

## Perubahan konfigurasi

| Konfigurasi | Perubahan | Dampak |
|---|---|---|
| SOW Stage | Grup setiap stage disamakan dengan server dev: Draft = Engineer Manager, Engineering SPV = Engineer (*SOW / User*), lalu Engineer Manager, PPIC SPV, B&P Manager, PSES SPV | Engineer bisa Confirm stage Engineering SPV (sebelumnya hanya admin) |
| WOR Request Stage *Manager Approval* | *Sales Radar Module / Manager* diganti *Sales SF Module / Manager*; stage *Done* ditambah *Sales SF Module / Manager* | Manager Sales yang approve WOR Draft |
| Bond Stage *Manager* | *Sales Radar Module / Manager* diganti *Sales SF Module / Manager* | Manager Sales yang approve Bond |
| Project Stage *To Do* | Ditambah *Project / User* | Tim operasional (Kukuh) bisa memulai Project |
| Access Rights | Baru: `access_spv_pses_vit_generate_pc_wizard` untuk grup *Engineering Scope of Work Module / Spv Pricing & Sales Estimator* | PSES SPV bisa Generate PC |

## Hak yang tidak bisa dicabut (bawaan modul)

Beberapa grup otomatis membawa grup lain, sehingga hak berikut tetap ada walaupun tidak sesuai matriks:

| Grup | Otomatis membawa | Akibat |
|---|---|---|
| *Sales Radar Module / Editor* (Sales Engineer) | *Sales Radar Module / Manager* | Sales Engineer bisa Change Sales dan melihat semua Radar. Tidak lagi berpengaruh ke approval WOR Draft/Bond karena stage-nya sudah memakai *SF Manager*. |
| *Sales SF Module / Director Sales Marketing* | *Sales SF Module / Manager* | Director S&M juga bisa approve SF di stage Manager Sales. |
| *Sales Bank Guarantee Module / User* | *Sales Bank Guarantee Module / Editor* | Siapa pun yang diberi akses baca Bond lewat grup ini juga bisa membuat Bond. |
| *Sales Radar Module / User* | *Sales Customer Survey Module / Manager* | Siapa pun yang diberi grup ini bisa membuat Customer Survey. |

Hierarki ini ada di definisi grup modul; mengubahnya perlu perubahan kode.

## Mengembalikan kondisi semula

Kondisi sebelum perubahan (grup setiap user, Allowed Departments, grup setiap stage, Access Rights Generate PC) disimpan di `tools/backup_akses_lokal_20261216.json`. Kata sandi lama user lokal tidak disimpan dan tidak bisa dikembalikan.

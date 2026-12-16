# User Guide CRM PT Taka Turbomachinery Indonesia (Odoo 16)

Panduan ini menjelaskan alur penjualan (CRM) di Odoo dari awal sampai akhir. Alurnya dimulai dari peluang penjualan (**Radar**), lalu estimasi biaya, penawaran harga, dan pembuatan job (**WOR**). Setelah itu ada jaminan bank (Bond), penagihan (Invoice), dan instruksi jemput/kirim barang (**PI/DI/DO**). Alur ditutup dengan **Customer Survey** setelah job selesai.

Setiap bab berisi:
- tujuan bab dan siapa yang mengerjakan,
- letak menu,
- langkah kerja dengan screenshot,
- penjelasan field (isian), tombol, dan pesan error yang mungkin muncul,
- tips.

Istilah yang belum Anda kenal bisa dicari di [daftar istilah Bab 0.2](00-pendahuluan.md#02-istilah).

**Versi HTML:** buka [index.html](index.html) di browser. Di sana ada navigasi per bab, kotak pencarian, dan gambar yang bisa diperbesar.

Semua screenshot memakai **data contoh (DEMO)**. Data contoh ini mengikuti satu cerita yang utuh, sehingga urutan bab bisa langsung dipakai sebagai urutan video.

## Cerita contoh yang dipakai di seluruh guide

> **PT Demo Energi Nusantara** (Cilegon) membutuhkan **overhaul Gas Turbine GT-01**.
> Sales membuat Radar `0007/RAD/1226` dengan OE Value (perkiraan nilai dari customer) Rp 850 juta. Tim Engineering menyusun SOW `0012/SOW/1226`. Estimator menghitung biaya di PC `0011/PC/1226` (COGS Rp 425,6 juta). Sales lalu menetapkan harga jual di SF `0006/SF/1226` (Rp 850 juta, margin 49,93%). Customer menyetujui penawaran (SPH `002/SPH/1226`), sehingga Radar menjadi **Win**.
> Setelah itu terbentuk WOR Draft `26154`, lalu WOR `26154` beserta Project-nya. Performance Bond `0009/BG-SM/1226` diterbitkan. Termin 1 ditagih. Unit dijemput dengan PI `006/PI/1226` dan dikerjakan sampai selesai. Unit lalu dikirim kembali dengan DI `008/DI/1226` dan DO `0008/DO/1226`. Setelah semua termin tertagih dan WOR **Closed**, Sales Support mengisi **Customer Survey**. Survey ini belum ada di data demo karena WOR demo belum Closed.

## Peta alur end-to-end

```
 ┌───────────────┐   ┌──────────┐ Send To  ┌─────────┐        ┌──────────┐        ┌─────────┐
 │Projection Plan│──►│  RADAR   │─Inquiry─►│  RADAR  │──SOW──►│   SOW    │─Gen.──►│   PC    │
 │  (RKAP)       │   │Prospect. │          │ Inquiry │ (otom.)│(Project) │  PC    │(Sales)  │
 └───────────────┘   └──────────┘          └─────────┘        └──────────┘        └────┬────┘
                                                                                        │ Create SF
 ┌──────────┐  Win   ┌──────────┐ Send To Quotation  ┌──────────┐   approval    ┌──────▼───┐
 │ WOR DRAFT│◄──────│  RADAR   │◄───────────────────│   SF     │◄──────────────│   SF     │
 │ (otom.)  │ +Radar │Quotation │  (+ Print SPH)     │  Done    │               │  Draft   │
 └────┬─────┘ Resume └──────────┘                    └──────────┘               └──────────┘
      │ Draft → Manager Approval → Budgeting → Confirm
 ┌────▼─────┐   ┌──────────┐   ┌────────────────────────────┐   ┌────────────────┐
 │   WOR    │──►│ PROJECT  │   │ Bond (Performance/Maint.)  │   │ Invoice Plan → │
 │ No Start │   │ & Budget │   │ PI (pickup) / DI → DO      │   │ Schedule Inv.→ │
 └────┬─────┘   └──────────┘   └────────────────────────────┘   │ Invoice        │
      │ Project In Progress → WOR In Progress → Project Done → WOR Finished       └────────────────┘
      └──► Completed → Closed (setelah tertagih 100%) → Customer Survey
```

## Daftar isi

| No | Bab | Isi singkat |
|---|---|---|
| 0 | [Pendahuluan](00-pendahuluan.md) | Login, navigasi, istilah, peran & hak akses, aturan umum (stage, Confirm, tanda tangan elektronik), persiapan sebelum demo |
| 1 | [Radar & Projection Plan](01-radar.md) | RKAP, membuat Radar, Sales Activity, Inquiry, Quotation, SPH, Win/Lost/Postponed/No Quote, Radar Resume |
| 2 | [SOW, Production Cost & Selling Price Form](02-sow-pc-sf.md) | Lingkup pekerjaan (SOW), estimasi biaya (COGS) dan approval bertingkat, harga jual dan Set Goal |
| 3 | [WOR Draft](03-wor-draft.md) | Draft dari Radar Win, Invoice Plan, Budgeting, approval, pembuatan WOR otomatis, notifikasi |
| 4 | [WOR & Project](04-wor.md) | Status WOR, tab-tab WOR, Project, Update/Addendum, upload dokumen WOR (WOR Document) |
| 5 | [Bond (Surat Jaminan)](05-bond.md) | Bid / Performance / Maintenance Bond |
| 6 | [Invoice Plan & Penagihan](06-invoice.md) | Schedule Invoice, Create Invoice, Lead Time (BAST / DO) |
| 7 | [Pick up Instruction (PI)](07-pi.md) | Pickup by Taka / Send by Customer, Vendor / Customer, Logistic Approval, In Progress |
| 8 | [Delivery Instruction (DI) & Delivery Order (DO)](08-di-do.md) | DI, DO otomatis, approval DO |
| 9 | [Print Dokumen](09-print-dokumen.md) | SPH, SF, WOR, Bond, PI, DI, DO (Radar tidak punya print) |
| 10 | [Dashboard & Monitoring](10-dashboard-monitoring.md) | Dashboard Radar, WOR, Analysis, Production Cost, Monitoring Excel, laporan Sales/Cash In By Salesman |
| 11 | [Konfigurasi & Master Data](11-konfigurasi.md) | Stage, Type Radar, notifikasi, master customer/equipment (untuk admin) |
| 12 | [FAQ & Pesan Error](12-faq-error.md) | Daftar pesan error beserta penyebab dan solusinya |
| 13 | [Monitoring WOR per Bulan per Sales Engineer](13-monitoring-wor-sales.md) | Dashboard WOR (Sales) per bulan per Sales, membuka rincian angka, Revenue Invoice, Excel WOR By Salesman |
| 14 | [Customer Survey](14-customer-survey.md) | Survey kepuasan customer untuk WOR Closed, penilaian bintang, Customer Survey Dashboard |
| L1 | [Rencana Video](lampiran-rencana-video.md) | Pembagian episode, urutan scene, dan poin narasi |
| L2 | [Catatan Temuan Sistem](lampiran-catatan-temuan.md) | Temuan bug/konfigurasi untuk tim IT/admin (bukan untuk end user) |
| D1 | [Skenario Demo CRM & Sales](demo/skenario-demo-crm-sales.md) | Naskah demo end-to-end di server dev: pemeran sesuai matriks akses, persiapan H-1, 14 babak, antisipasi masalah (PDF: `pdf/Skenario_Demo_CRM_Sales.pdf`) |
| D2 | [Review Akses User Server Dev](demo/review-akses-dev.md) | Akses 23 user di server dev vs matriks, hambatan demo B1–B6 dan status perbaikannya |
| D3 | [Akses User untuk Demo di Server Lokal](demo/akses-user-lokal.md) | User lokal yang disamakan dengan matriks, perubahan grup & stage, cara mengembalikan |
| D4 | [Hasil Gladi di Server Lokal](demo/hasil-gladi-lokal.md) | Hasil uji jalan skenario demo dengan login setiap peran |

## Untuk tim IT / pengelola guide

Bagian ini tidak perlu dibaca oleh pengguna biasa.

### Struktur folder

```
user-guide-crm/
├── README.md, 00-…md s/d 14-…md, lampiran-…md   ← dokumen guide
├── index.html         ← versi HTML (dibuat dari file .md; butuh folder images/ di sebelahnya)
├── images/            ← 130 screenshot, dikelompokkan per bab
├── pdf/               ← versi PDF guide (mis. User_Guide_Monitoring_WOR_Sales_Engineer.pdf)
├── research/          ← catatan riset teknis (sumber kode, file:baris)
└── tools/             ← script Playwright untuk mengambil ulang screenshot (shot.js)
```

> **Mengambil ulang screenshot.** Kalau tampilan sistem berubah, login dulu dengan `ODOO_USER=… ODOO_PASS=… node tools/login.js`, lalu jalankan `node tools/shot.js <file-job.json>`. Contoh file job ada di `tools/contoh-job.json`. File `tools/state.json` berisi sesi login, jadi **jangan ikut dibagikan**.

> **Membuat HTML.** `index.html` dibuat dari file .md dan tidak berubah sendiri. Pilih salah satu:
> - Sekali jalan: `python3 tools/build_html.py`.
> - Otomatis: biarkan `python3 tools/watch_html.py` berjalan di Terminal. Setiap kali file .md, README, gambar di `images/`, atau script build disimpan, `index.html` dibuat ulang dalam 1–2 detik (berhenti dengan Ctrl+C).
> Cukup `python3` bawaan, tanpa paket tambahan. Bab baru harus ditambahkan dulu ke daftar `GROUPS` di `tools/build_html.py`; peta alur dan tabel peran di halaman depan diatur di `FLOW` dan `ROLES` pada file yang sama.

> **Membuat PDF.** `python3 tools/md2pdf.py out.html "Judul" "Subjudul" 13-monitoring-wor-sales.md` lalu `node tools/pdf.js out.html pdf/hasil.pdf`. Bisa diisi beberapa bab sekaligus; gambar yang sangat lebar otomatis ditaruh di halaman landscape.

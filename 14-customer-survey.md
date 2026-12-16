# 14. Customer Survey

**Tujuan:** mencatat penilaian kepuasan customer atas satu job (WOR) yang sudah selesai dan ditutup, lalu memantau hasilnya di dashboard.
**Menu:** **Sales › WOR › Customer Survey** (input survey) dan **My Dashboard › Customer Survey Dashboard** (rekap).

**Siapa yang mengerjakan ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):**
- Sales Support SPV dan Sales Support Staff **C**: membuat, mengubah, dan menghapus survey.
- Sales Engineer, Manager Sales, dan Director S&M **R**: hanya melihat survey.
- Customer Survey Dashboard hanya tampil untuk Sales Support (SPV dan Staff).

Grup akses yang dicek (untuk admin): pembuat survey butuh *Sales Customer Survey Module / Manager*; yang hanya melihat butuh *Sales Customer Survey Module / User*. Customer Survey Dashboard tampil untuk grup *Sales Customer Survey Module / Manager* dan *Supervisor Sales Support*.

**Kapan diisi:** setelah WOR berstatus **Closed**, yaitu sudah tertagih 100% (lihat [Bab 4](04-wor.md#status-wor)). Satu WOR hanya bisa punya satu survey.

> **Customer Survey berbeda dengan dokumen CST.** Di tab Document Support WOR ada dokumen **Customer Survey Testimoni (CST)**. Dokumen ini di-upload oleh *Customer Relation & Tender Administrator* lewat WOR Document ([Bab 4](04-wor.md#wor-document-upload-dokumen-pendukung-dms)).
> - CST adalah **file**, yaitu scan lembar survey/testimoni dari customer.
> - Menu Customer Survey berisi **data penilaian** yang diketik ke sistem.
>
> Keduanya tidak terhubung otomatis. Upload CST tidak membuat survey, dan survey tidak mengisi CST. Biasanya isi survey diketik dari lembar CST yang sama.

## 14.1 Daftar Customer Survey

Buka **Sales › WOR › Customer Survey**.

![Menu Sales › WOR › Customer Survey (daftar masih kosong)](images/14-customer-survey/01-customer-survey-list.png)

Kolom di daftar: No Survey, Date, WOR, Name (nama responden), Position, Company, Desc, dan **Average Survey Score** (nilai rata-rata). Untuk menampilkan nilai per pertanyaan, klik ikon pengatur kolom di kanan. Selain List, ada juga tampilan Kanban, Pivot, Kalender, dan Grafik.

> Di data contoh belum ada survey dan belum ada WOR berstatus Closed. Karena itu daftar masih kosong, dan screenshot form di bawah diambil dari form baru yang **tidak disimpan**.

## 14.2 Membuat survey

1. Klik **New**. Nomor survey tampil *New* dan stage (tahap dokumen) **Draft**.

   ![Form Customer Survey baru](images/14-customer-survey/02-customer-survey-form.png)

2. Pilih **WOR**. Pilihannya hanya WOR berstatus **Closed** yang belum punya survey. Kalau muncul *No records*, berarti belum ada WOR yang memenuhi syarat.

   ![Pilihan WOR kosong karena belum ada WOR Closed](images/14-customer-survey/03-pilih-wor.png)

3. Setelah WOR dipilih, data job terisi otomatis dan tidak bisa diubah: Sales, Company (customer), Name of Project, Category, Priority, Man Days, Man Hours, Duration, dan Period.
4. Isi data responden dan penilaian (lihat tabel di bawah).
5. Klik **Save**. Nomor survey terbentuk dengan format `001/CS/1226` (nomor urut/CS/bulan-tahun).
6. Klik **CONFIRM**. Survey pindah ke stage **Done**. Setelah Done, semua isian terkunci.

### Field

| Field | Isi | Wajib |
|---|---|---|
| WOR | WOR Closed yang disurvey | – |
| Date | Tanggal survey (otomatis hari ini) | – |
| Name | Nama responden di pihak customer | Ya |
| Position | Jabatan responden | Ya |
| Email | Email responden | Ya |
| Phone | Telepon responden | – |
| Sales, Company, Name of Project, Category, Priority, Man Days, Man Hours, Duration, Period | Diambil dari WOR | Otomatis |
| Comment | Komentar dan saran customer | – |

### Pertanyaan penilaian

Setiap pertanyaan dinilai dengan bintang 1–5:

| Bintang | Arti |
|---|---|
| 1 | Very Dissatisfied |
| 2 | Dissatisfied |
| 3 | Average |
| 4 | Satisfied |
| 5 | Very Satisfied |

Pertanyaan:
1. Service in Responding to Customer Complaint
2. Service in Administration Document
3. Our Standard Health and Safety
4. Service in Submitting Progress Report
5. Our Workshop Facilities in Turbomachinery Repair
6. Compliance with Quality of Offering Services
7. Compliance with Quality of Witness and After Sales
8. Our Submitted Quotation
9. Compliance with Delivery Schedule
10. Overall assesment of Taka Turbo Services

**Average Survey Score** dihitung otomatis. Nilainya adalah rata-rata bintang dari pertanyaan yang sudah dinilai, dibulatkan ke bintang terdekat. Pertanyaan yang belum pernah diklik tidak ikut dihitung.

> **Hati-hati:** kalau Anda klik bintang yang sama sekali lagi, nilainya menjadi kosong (0 bintang). Nilai 0 ini ikut dihitung dan menurunkan rata-rata. Pastikan semua pertanyaan sudah terisi sebelum Confirm.

## 14.3 Stage dan tombol

```
Draft ──CONFIRM──► Done
  ◄────CANCEL──────┘
```

| Stage | Tombol | Keterangan |
|---|---|---|
| **Draft** | CONFIRM | Semua field bisa diisi |
| **Done** | CANCEL | Semua field terkunci. *Cancel* mengembalikan survey ke Draft supaya bisa dikoreksi |

Survey hanya bisa dihapus saat Draft. Di stage lain muncul pesan *"Cannot delete non draft record!"*. Menu Action (Duplicate/Delete) di form disembunyikan.

**Print:** Customer Survey **tidak punya print**. Menu Print sengaja disembunyikan. Lampirkan bukti fisik survey sebagai dokumen CST di WOR.

## 14.4 Customer Survey Dashboard

Buka **My Dashboard › Customer Survey Dashboard**. Setiap pertanyaan penilaian (10 pertanyaan di atas) punya dua kartu:

- **Tabel** (kiri): jumlah survey per tingkat kepuasan (Very Dissatisfied sampai Very Satisfied) dan Grand Total.
- **Pie chart** (kanan): proporsi tingkat kepuasan untuk pertanyaan itu.

![Customer Survey Dashboard (belum ada data)](images/14-customer-survey/04-customer-survey-dashboard.png)

Hal yang perlu diketahui:
- Dashboard menghitung **semua** survey (Draft maupun Done), tanpa batas periode.
- Kalau belum ada survey, tabel berisi 0 dan pie chart menampilkan *No data available*.
- Tombol **Create New Chart**, **Generate With AI**, dan ikon pensil hanya untuk admin yang mengatur tampilan dashboard. Tombol-tombol ini tidak dipakai untuk input survey.

## 14.5 Tips

- Isi survey segera setelah WOR Closed dan lembar survey dari customer (CST) sudah diterima.
- Kalau WOR yang dicari tidak muncul di pilihan, cek status WOR (harus Closed). Pastikan juga belum ada survey lain untuk WOR itu.
- Untuk melihat hasil per customer, gunakan **Group By › Company** atau tampilan Pivot di daftar survey.

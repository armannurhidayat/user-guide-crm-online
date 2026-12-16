# 3. WOR Draft

**Tujuan:** mengajukan rilis job. WOR Draft harus disetujui dulu sebelum menjadi WOR resmi, lengkap dengan Project dan Budget.
**Pelaku:** Sales Engineer, Manager Sales, Pricing & Sales Estimator SPV (PSES SPV).
**Hak akses WOR Draft ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **C**; Manager Sales **A**; President Director, Director S&M, dan Sales Support SPV **R**. Stage Budgeting di-Confirm oleh Pricing & Sales Estimator SPV. Tugas ini belum tercantum di matriks.
**Menu:** **Sales › WOR › WOR Draft**. WOR Draft yang sudah Done tidak tampil lagi di daftar ini.

![Daftar WOR Draft](images/03-wor-draft/01-wor-draft-list.png)

## Cara WOR Draft terbentuk

| Sumber | Keterangan |
|---|---|
| **Radar Win** (jalur utama) | Dibuat otomatis. Data ikut tersalin: customer, sales, tanggal, kategori, TKDN, equipment, task, budget, dan harga (dari SF/SPH) |
| **Manual / urgent** | Klik Sales › WOR › WOR Draft › **New**. Draft ini otomatis ditandai **Is Urgent**. Type Radar wajib diisi |
| **Warranty** | WOR Warranty → SOW Warranty → PC Warranty Done → WOR Draft dibuat otomatis. Di form ada banner *Warranty Notice* |
| **SF Addendum** (Create New WOR = Yes) | Berasal dari proses Update/Addendum WOR. Lihat [Bab 4](04-wor.md) |

Nomor WOR Draft = 2 digit tahun + nomor urut, misalnya `26154`. WOR yang nanti terbentuk memakai nomor yang sama.

## Notifikasi otomatis

- **Saat WOR Draft dibuat**, email **[WOR Baru] WOR …** terkirim ke tim T&E. Penerimanya diatur admin di WOR Notification. Email ini juga tercatat di chatter. Isinya data WOR dan tombol **Open WOR Draft**.
- **Setiap hari pukul 08:00 WIB**, selama WOR Draft belum Done, Sales menerima email **[Reminder] …** dan To-Do *"WOR Draft belum Done"*.

## Form WOR Draft (stage Draft)

![WOR Draft stage Draft](images/03-wor-draft/02-wor-draft-form-draft.png)

| Field | Keterangan |
|---|---|
| Radar, Customer, Sales, Category, Priority, Agent | Diambil dari Radar. Category dan Priority hanya bisa diubah di draft urgent |
| **PO/SPK/LOI/RKS No.** | Nomor PO customer. Isi sebelum approval |
| Desc* | Deskripsi pekerjaan |
| Duration*, Order Date, Delivery Date | Delivery Date = Order Date + Duration |
| Man Hours, Man Days | Diambil dari PC |
| TKDN*, Currency, **Price Total** | Nilai kontrak |
| Warranty Period (months) | Masa garansi dalam bulan |

### Tab-tab

| Tab | Isi |
|---|---|
| **Equipment** | Unit customer. Qty wajib diisi |
| **Invoice Plan** | Termin penagihan: Termin, Description, Target Progress, Duration, Persentase, Amount. **Total maksimal 100%** |
| **Budgeting** | Rencana anggaran. Lihat penjelasan di bawah tabel ini |
| **Document Support** | Dokumen pendukung per jenis, beserta jabatan PIC-nya |
| **RKS/KAK/TOR/SOW** | Dokumen tender dari Radar |
| **Scope Of Works**, **Notes** | Uraian lingkup pekerjaan dan catatan |
| Price List | Hanya untuk kategori Trading (Export/Import Excel) |

**Tab Budgeting** berisi dua jenis baris anggaran. Keduanya dibuat otomatis saat WOR Draft terbentuk:
- Baris **PC**: pos biaya dari PC (Labour, Material, Subcontractor, Overhead). Kolom Budget Item berisi **PC**.
- Baris **SF**: pos biaya marketing dari Marketing Summary Worksheet SF. Kolom Budget Item berisi **SF**.

Baris yang tampil tergantung stage:
- Draft dan Manager Approval: hanya baris **SF**.
- Budgeting: hanya baris **PC**.
- Setelah Done: semua baris.

![Tab Invoice Plan – 3 termin (30% / 40% / 30%)](images/03-wor-draft/03-tab-invoice-plan.png)
![Tab Document Support](images/03-wor-draft/05-tab-document-support.png)

## Alur approval

| Stage | Yang meng-approve | Yang terjadi |
|---|---|---|
| **Draft** | Sales Engineer | Lengkapi data, lalu klik **Confirm** (*"Are you sure you want to Confirm this document?"*) |
| **Manager Approval** | Manager Sales | Klik Confirm atau **Correction**. Kalau baris Budget masih kosong, baris itu dibuat otomatis saat Confirm |
| **Budgeting** | Pricing & Sales Estimator SPV | Cek atau isi Planned Amount, lalu klik **Confirm**. Langkah ini **membuat WOR** |
| **Done** | – | Selesai |
| Correction | Sales Engineer | Klik **Cancel** atau **Reset To Draft** |

> Grup akses yang dibutuhkan untuk setiap stage ada di tabel [Bab 0.3](00-pendahuluan.md#03-peran-dan-hak-akses). Kalau tombol Confirm tidak muncul, tunjukkan tabel itu ke admin.

![Stage Manager Approval](images/03-wor-draft/06-manager-approval.png)

**Tombol CREATE PERFORMANCE BOND** membuat Performance Bond dari WOR Draft. Tombol ini hanya ada sebelum Done, dan hanya bisa dipakai sekali. Lihat [Bab 5](05-bond.md).

**Correction:**
1. Klik **CORRECTION**.
2. Isi alasan (Remarks, wajib) di jendela berjudul *Reason for cancellation*.
3. Klik **CONFIRM**. Alasan tercatat di chatter. Dokumen pindah ke stage Correction (bukan Cancel).

![Wizard Correction](images/03-wor-draft/07-correction-wizard.png)

**Budgeting:** anggaran per pos terisi dari PC. Contoh pos: Labour, Subcontractor, Material, dan pos overhead seperti *Proyek Dalam Penyelesaian Beban Barang Habis Pakai T&E*. Total demo Rp 395,6 jt. Email **[WOR Baru]** terlihat di chatter bagian bawah.

> **Catatan Budgeting.** Biaya PC masuk Budget berdasarkan *Budgetary Position* yang diatur admin di Template Sales. Biaya dari template yang belum punya Budgetary Position tidak masuk Budget. Saat ini ini berlaku untuk semua template Equipment dan template Overhead *Customs Clearance*. Pada demo, Equipment Rp 30 jt tidak muncul karena alasan ini. Kalau biaya tersebut perlu dianggarkan, tambahkan manual di stage Budgeting.

![Stage Budgeting – tab Budgeting](images/03-wor-draft/08-budgeting-stage.png)

## Confirm di Budgeting membuat apa saja?

Sistem otomatis membuat:
1. **WOR** dengan status **No Start** dan nomor yang sama. Nilainya = Price Total. Invoice Plan, Document Support, dan RKS ikut pindah ke WOR.
2. **Project** dengan nama = nomor WOR, beserta task dari PC/SOW dan Analytic Account (akun pencatat biaya project).
3. **Budget** "BUDGET <WOR>" yang langsung tervalidasi.
4. Performance Bond yang sudah dibuat dari WOR Draft dikaitkan ke WOR.

Muncul pesan *"WOR document with no … has been created"*. WOR Draft menjadi **Done** dan punya smart button **WOR** dan **Budgets**.

![WOR Draft Done](images/03-wor-draft/09-wor-draft-done.png)

> **WOR Draft urgent (tanpa Radar):** saat Done, sistem otomatis membuat Radar berstatus **Win**. Radar ini tercatat sebagai Unplanned Opportunity di RKAP. Syaratnya, Projection Plan tahun berjalan sudah dibuat.

## Validasi yang sering muncul

| Pesan | Solusi |
|---|---|
| *Jumlah presentasi Termin … melebihi …* | Total persentase Invoice Plan lebih dari 100%. Perbaiki termin |
| *The Period must not be empty before proceeding to create WOR.* | Isi Order Date dan Delivery Date |
| *Job already exists; duplicate Job are not allowed.* | Nomor job sudah dipakai |
| *Cannot delete non draft record!* | Hanya dokumen di stage Draft yang bisa dihapus |

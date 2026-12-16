# 4. WOR (Work Order Release) & Project

**Tujuan:** WOR adalah job resmi. Job ini dikerjakan, ditagih, lalu ditutup.
**Menu:** **Sales › WOR › WOR**. Tidak ada tombol New. WOR selalu berasal dari WOR Draft ([Bab 3](03-wor-draft.md)).
**Hak akses WOR ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **E** (mengubah WOR miliknya sendiri: Invoice Plan, Update, dokumen, Bond); Manager Sales, Direksi, Sales Support SPV, dan Sales Support Staff **R**. Perubahan status WOR ke Completed dan Closed dilakukan tim Commercial.

![Daftar WOR](images/04-wor/01-wor-list.png)

Kolom di daftar: WOR No, Date, Customer, Description, Agent, Sales, Closing Date, Total Price, Total Invoice, By % (persentase yang sudah ditagih), State, dan tombol **Preview** (print WOR).

## Status WOR

```
No Start ──(Project dikonfirmasi ke In Progress)──► In Progress ──(Project Done, semua task 100%)──► Finished
   ──Completed──► Completed ──Closed (invoice 100%)──► Closed
```

| Status | Cara mencapai | Tombol penting di status ini |
|---|---|---|
| **No Start** | Otomatis dari WOR Draft | Create Performance Bond, Cancel |
| **In Progress** | **Otomatis** saat Project dikonfirmasi ke In Progress | **Update**, Create Performance Bond, Cancel (hanya user tertentu) |
| **Finished** | **Otomatis** saat Project Done (semua task 100%) | **Completed**, Create Maintenance Bond |
| **Completed** | Klik tombol *Completed*. Budget project otomatis menjadi Done | **Closed**, Create Maintenance Bond |
| **Closed** | Klik tombol *Closed*. Hanya bisa kalau sudah tertagih 100% | – |
| Cancelled | Klik tombol *Cancel* | – |

Tombol **Completed** ditolak kalau project masih punya Material Request, Purchase Request, atau Stock Request yang belum selesai. Pesannya: *"Cannot complete this project. Please resolve the following pending documents first: …"*.

Tombol **INVOICE** per termin (di tab Invoice Plan) tersedia di semua status, kecuali Cancelled, Hold, dan Closed. Termin DP (uang muka) biasanya sudah dijadwalkan sejak No Start. Lihat [Bab 6](06-invoice.md).

**Masa garansi tidak mengubah status WOR.** Setelah tanggal *Start Warranty* (tab Warranty) tercapai, WOR yang Finished/Completed/Closed menampilkan pita **Warranty**. Tombol **Create SOW Warranty** juga muncul, selama termin retensi belum di-upload. Status Hold dan Warranty tidak dipakai pada pengaturan saat ini. Tombol Hold diganti dengan **Update**.

> Tab dan tombol yang tampil di WOR diatur admin per grup akses (di *WOR Page Configuration*). Karena itu, user yang berbeda bisa melihat tab yang berbeda.

## Form WOR

![WOR status No Start](images/04-wor/02-wor-form-no-start.png)

Bagian atas form berisi: Radar, Customer, **PO/SPK/LOI/RKS No** (wajib), Description, Qty/UoM/Price Total, Category, Priority, Order Date dan Delivery Date (hanya bisa diubah saat No Start), Duration, Man Days/Hours, dan TKDN.

| Tab | Isi |
|---|---|
| **Invoice Plan** | Termin dari WOR Draft. Ada tombol **INVOICE** di setiap baris (lihat [Bab 6](06-invoice.md)) |
| **Equipment** | Unit yang dikerjakan |
| **Warranty** | Warranty Period, Start Warranty, dan Expire Warranty |
| **Scope Of Work**, **Note** | Lingkup pekerjaan dan catatan |
| **Document Support** | Daftar dokumen wajib, Date Request, PIC, Date Upload |
| **RKS/KAK/TOR/SOW** | Dokumen tender |
| **Schedule** | Task project: % selesai, jam, jadwal, mesin, dan task yang harus selesai lebih dulu (predecessor) |
| **Total Hours Summary** | Jam rencana dibandingkan jam realisasi per unit |

![Tab Invoice Plan](images/04-wor/03-tab-invoice-plan.png)
![Tab Warranty](images/04-wor/04-tab-warranty.png)
![Tab Document Support](images/04-wor/05-tab-document-support.png)
![Tab Schedule](images/04-wor/06-tab-schedule.png)

**Smart button:** Projects (muncul setelah In Progress), Invoices, DI/SPPB, PI/SPPB, Memo (Findings), Performance/Maintenance Bond, SOW Warranty, Customer Preview.

## Project

Project dibuat otomatis bersama WOR. Namanya sama dengan nomor WOR, dan task-nya diambil dari SOW. Tim operasional mengelola pelaksanaan pekerjaan di sini. Buka lewat aplikasi **Project**, lalu cari nomor WOR (misalnya 26154). Smart button **Projects** di WOR baru muncul setelah WOR In Progress.

![Project 26154](images/04-wor/07-project.png)

- **Confirm pertama** (To Do → In Progress): WOR otomatis menjadi **In Progress**.
- Progress task terisi dari catatan jam kerja (timesheet) teknisi.
- **Confirm kedua** (In Progress → Done) hanya bisa kalau semua task sudah 100%. Kalau belum, muncul pesan *"Pastikan progress semua task sudah selesai sebelum mengkonfirmasi project ini."* Setelah Project Done, WOR otomatis menjadi **Finished**.

![WOR In Progress](images/04-wor/08-wor-in-progress.png)
![WOR Finished – tombol Completed & Create Maintenance Bond](images/04-wor/14-wor-finished.png)

## Update WOR (Modify / Addendum)

Pada WOR **In Progress**, klik **UPDATE**. Jendela **WOR Findings** terbuka:

![WOR Findings](images/04-wor/09-update-wizard.png)

| Pilihan | Fungsi |
|---|---|
| **Modify WOR** | Mengubah Description, Order/Delivery Date, Sales, Unit Price, dan baris lingkup pekerjaan. Klik **UPDATE WOR**, lalu jawab *"Do you really want to update this Work Order Release (WOR)?"*. Muncul pesan *"The WOR document has been successfully updated."* |
| **Addendum** | Klik **CREATE FINDING MEMO**. Isian wajib: WOR Revision (Additional, atau Deduction nor Additional), Order Date dan Delivery Date revisi, Notes, Attachment. Setelah Memo Done, alurnya: SOW baru → PC → **SF Addendum** |

**SF Addendum** punya batas perubahan harga **10% (Max)**. Kalau perubahan lebih dari 10%, *Create New WOR* harus = Yes. Saat SF Addendum **Released**:
- Yes: sistem membuat WOR Draft baru.
- No: sistem menambah baris tambahan/pengurangan di WOR yang sama.

## WOR Document: upload dokumen pendukung (DMS)

**Menu:** aplikasi **Commercial Documents › WOR Document**. Anda hanya melihat dokumen yang **jabatan PIC-nya** sama dengan jabatan Anda (kecuali admin). Filter awalnya *No File Attached* (belum ada file).

![WOR Document difilter WOR 26154](images/04-wor/11-wor-document-list.png)

1. Cari WOR: ketik nomornya, lalu pilih *Search WOR for…*.
2. Klik **Upload** pada dokumen yang menjadi tanggung jawab Anda.
3. Form DMS terbuka dengan data yang sudah terisi (Type WOR, Document Type, Category). Klik **UPLOAD YOUR FILE**, lalu Save.
4. File otomatis muncul di tab Document Support WOR. Kolom Date Upload terisi.

![Form upload DMS](images/04-wor/12-wor-document-upload-dms.png)

PIC untuk setiap jenis dokumen (pengaturan saat ini):

| Dokumen | PIC jabatan |
|---|---|
| ARR, FIR, SIR; PMI (dokumen Radar yang ikut terbawa) | NDT Inspector |
| BA Customer (BAS), Customer Survey Testimoni (CST) | Customer Relation & Tender Administrator |
| BA Internal (BAP) | PPIC Supervisor |
| BAST | Customer Service |
| Performance Bond, Maintenance Bond, Sales Invoice | Finance Supervisor |

> Dokumen harus sudah di-upload ke DMS sebelum termin bisa dijadwalkan untuk ditagih. Lihat [Bab 6](06-invoice.md).

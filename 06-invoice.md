# 6. Invoice Plan & Penagihan

**Tujuan:** menagih customer per termin, sesuai Invoice Plan di WOR.
**Pelaku:**
- Sales: menjadwalkan termin yang akan ditagih.
- Finance/AR: membuat invoice. Hanya user dengan grup *Sales Bank Guarantee Module / Verifikasi* yang bisa melihat aplikasi Schedule Invoice.

```
Invoice Plan (WOR) ──INVOICE──► Schedule Invoice (pilih dokumen DMS) ──► app Schedule Invoice
      ──Action › Create Invoice──► Customer Invoice (Draft) ──► termin = Invoiced
```

## Langkah 1 – Sales menjadwalkan termin

1. Pastikan dokumen pendukung termin sudah di-upload ke DMS. Lihat [Bab 4 – WOR Document](04-wor.md#wor-document-upload-dokumen-pendukung-dms).
2. Buka WOR, lalu buka tab **Invoice Plan**.
3. Klik **INVOICE** pada termin yang akan ditagih.
4. Pop-up **Schedule Invoice** terbuka. Pilih **Document**. Anda bisa memilih lebih dari satu.
5. Klik **OK**.

> **Jangan lupa memilih dokumen.** Sistem tetap menerima OK walaupun Document kosong. Tetapi termin itu tidak akan muncul di daftar Schedule Invoice milik Finance. Kalau ini terjadi, klik **INVOICE** lagi pada termin tersebut, lalu pilih dokumennya.

![Pop-up Schedule Invoice (contoh saat dokumen belum di-upload)](images/04-wor/10-invoice-schedule-wizard.png)

| Pesan | Arti |
|---|---|
| *Belum ada Document Support yang sudah di-upload ke DMS untuk WOR ini…* (kotak info di pop-up) | Upload dokumen dulu lewat WOR Document |
| *Invoice tidak boleh dilompati: … belum dibuat schedule-nya.* (tampil di pop-up, OK ditolak) | Termin harus dijadwalkan berurutan |
| *Termin ini sudah dibuat invoice.* | Termin sudah ditagih |

## Langkah 2 – Finance membuat invoice

**Menu:** aplikasi **Schedule Invoice › Schedule Invoice**. Daftar ini berisi termin yang sudah dijadwalkan Sales dan belum ditagih, beserta dokumen pendukungnya.

![Daftar Schedule Invoice](images/06-invoice/01-schedule-invoice-list.png)

1. Centang termin yang akan ditagih. Aturannya:
   - Beberapa termin boleh digabung dalam satu invoice, asalkan dari **WOR yang sama**. Kalau tidak, muncul pesan *"Only invoice plans of the same WOR can be combined into 1 invoice!"*
   - Termin Trading dan Retensi tidak bisa digabung dengan kategori lain.
   - Termin yang masih milik WOR Draft (kolom WOR kosong) ditolak dengan pesan *"Invoice plan without WOR cannot be invoiced, please create the WOR first!"*
2. Klik **Action › Create Invoice**.
3. Isi **Journal** dan **Invoice Date**.
4. Klik **CREATE INVOICE**.

![Wizard Create Invoice](images/06-invoice/02-create-invoice-wizard.png)

Invoice customer terbentuk dengan status Draft. Termin berubah menjadi **Invoiced**.

![Invoice Draft](images/06-invoice/03-invoice-draft.png)
![Invoice Plan WOR – termin 1 Invoiced](images/04-wor/13-wor-invoice-plan-invoiced.png)

Kalau jadwal perlu diperbaiki, Finance bisa klik **Correction** di Schedule Invoice. Muncul pertanyaan *"Batalkan schedule invoice ini dan kembalikan ke Sales untuk diperbaiki?"*. Jadwal dibatalkan dan termin kembali ke Sales.

## Lead Time

Lead Time mengukur kecepatan penagihan setelah serah terima atau pengiriman barang. Di invoice customer tampil field **Lead Time (days)**:

**Lead Time = Invoice Date − tanggal acuan**

Tanggal acuan tergantung jenis pekerjaan. Jenis pekerjaan ditentukan oleh field **Detasering** di Radar asal WOR:

| Jenis pekerjaan | Tanggal acuan |
|---|---|
| **Onsite** (Detasering dicentang) | Tanggal upload dokumen **BAST** di DMS. BAST itu harus **dipilih sebagai Document saat Schedule Invoice** termin tersebut. Kalau ada beberapa, yang dipakai adalah yang terakhir. BAST yang tidak dipilih di pop-up Schedule Invoice tidak dihitung |
| **Workshop** (Detasering tidak dicentang, atau WOR tanpa Radar) | **Date** pada **Delivery Order (DO)** WOR yang sudah **Done**. Date ini adalah tanggal DO terbentuk dari DI (saat Logistic Approval DI di-Confirm), bukan tanggal DO di-Approve menjadi Done. Kalau ada beberapa DO, yang dipakai adalah yang terakhir |

Hal yang perlu diketahui:
- Lead Time hanya tampil kalau tanggal acuannya sudah ada.
- Nilainya dihitung ulang setiap kali invoice dibuka.
- Kalau Invoice Date lebih awal dari tanggal acuan (misalnya termin DP), Lead Time bisa negatif.
- Detasering hanya bisa diubah saat Radar masih di stage **Prospecting**. Pastikan isinya benar sebelum **Send To Inquiry**.

Contoh demo: WOR 26154 adalah pekerjaan Workshop. Lead Time invoice termin 1 diukur dari Date DO `0008/DO/1226` (14-12-2026), dan hasilnya 0 hari. Sebelum DO itu Done, field Lead Time tidak tampil.

## Menutup WOR

Tombol **Closed** di WOR hanya berhasil kalau total invoice ≥ nilai WOR. Kalau belum, muncul pesan *"The invoice has not yet been billed 100% of the Purchase Order amount."*

> Menu lama **Sales › To Invoice › WOR To Invoice** saat ini dinonaktifkan. Gunakan aplikasi **Schedule Invoice**.

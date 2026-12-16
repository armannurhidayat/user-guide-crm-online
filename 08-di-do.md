# 8. Delivery Instruction (DI) & Delivery Order (DO)

**Tujuan:** DI adalah perintah dari Sales ke Logistik untuk **mengirim barang** ke customer atau vendor. Dari DI, sistem otomatis membuat **Delivery Order (DO)** untuk Logistik.
**Menu:** **Instruction › Instruction › Delivery Instruction (DI)**, lalu klik **New**. DO ada di **Inventory › Operations › Shipping › Delivery**.
**Hak akses Instruction ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **C**; Sales Support SPV **R**; approval DI/DO oleh WH Chief dan SPV Logistik (hak akses mereka ada di tab Inventory pada file matriks).

![Daftar DI](images/08-di-do/01-di-list.png)

## Alur

```
DI: Draft ─► Approve (WH Chief) ─► Logistic Approval (SPV Logistik) ─► In Progress ─► Done
                                                     │ Confirm
                                                     └──────► DO dibuat otomatis (Draft)
DO: Draft ─Approve─► SPV Logistik ─Approve─► Done
```

## Membuat DI (Draft)

| Field | Keterangan |
|---|---|
| **Type** | **Customer**: pilih **No. Jobs**. **Vendor**: No. Jobs disembunyikan, isi **Vendor** |
| **No. Jobs** | Hanya WOR berstatus **Finished** atau WOR kategori **Trading** yang muncul. WOR Completed/Closed tidak muncul. Goods Name dan alamat terisi otomatis |
| Date, Requestor | Terisi otomatis |
| **Requested Delivery Date**, **Expected time of Arrival** | Jadwal kirim dan perkiraan tiba |
| Customer / Vendor, Goods Name, PO/SPK/LOI/RKS No | Data tujuan |
| **Document Hand Over** + Document Name | Dokumen yang ikut diserahkan |
| Need Taka Logistic Man power | Perlu tenaga bongkar dari Logistik Taka? Kalau Yes, **Purpose** wajib diisi |
| Category / **Goods Receipt** | Category terisi otomatis dari WOR. **Goods Receipt** (GR, penerimaan barang) khusus WOR Trading: pilih GR, lalu baris detail terisi otomatis |
| **Receiver**: Receiver Name*, Receipt Address, **WA/Phone***, PIC Email | Penerima di tujuan |
| Tab **Detail Lines** | Code, Product, Desc, Qty, UoM. Bisa **Import Lines** dari file Excel (kolom: Code, Product, Description, Qty, UoM) atau **Export Lines** |
| Tab **Attachments** | **Wajib** di Draft. Lampirkan minimal 1 file *sebelum* Save atau Import Lines. Kalau tidak, muncul pesan *"Attachment is mandatory on Delivery Instruction. Please upload at least one attachment."* |

![DI Draft (Type Customer, No. Jobs 26154)](images/08-di-do/02-di-form-draft.png)
![DI baru – Type Vendor](images/08-di-do/03-di-new-type-vendor.png)

## Approval DI

1. **WH Chief** klik **CONFIRM** di stage **Approve**. Di stage ini juga ada tombol **Correction** (alasan wajib). Correction memindahkan DI ke stage Correction, lalu DI bisa di-**Reset To Draft**. Caranya sama seperti PI ([Bab 7](07-pi.md)).

   ![DI stage Logistic Approval](images/08-di-do/04-di-logistic-approval.png)

2. **SPV Logistik** klik **CONFIRM** di stage **Logistic Approval**. DI masuk **In Progress** dan **DO langsung terbentuk**. Smart button **1 Record Delivery** muncul di DI.

   ![DI In Progress – DO otomatis terbentuk](images/08-di-do/05-di-in-progress-do-created.png)

3. Setelah barang terkirim, **SPV Logistik** klik **CONFIRM** lagi. DI pindah dari In Progress ke **Done**.

Tombol **PRINT** di bagian atas form muncul di stage Done. Laporan *Delivery Instruction* juga ada di menu Print di semua stage.

![DI Done](images/08-di-do/10-di-done.png)

## Delivery Order (DO)

![Daftar Delivery](images/08-di-do/06-do-list.png)

DO terisi otomatis dari DI:
- Source Document (nomor DI),
- Job (WOR),
- PIC Customer,
- Ship To,
- **Expected Arrival**: diambil dari *Expected time of Arrival* di DI. Kalau DI tidak punya ETA, terisi tanggal hari ini,
- semua baris detail barang.

Logistik bisa melengkapi **Detail** dan **Note** selama DO masih Draft.

![DO Draft](images/08-di-do/07-do-form-draft.png)

| Status DO | Tombol |
|---|---|
| Draft | **Approve** (*"Are you sure to Approve this Delivery ?"*), Correction, Import/Export Lines |
| SPV Logistik | **Approve**, Correction |
| Done | – |
| Correction | **Reset to Draft** |

![DO di SPV Logistik](images/08-di-do/08-do-spv-logistik.png)
![DO Done](images/08-di-do/09-do-done.png)

Print **Download** (Delivery Order) ada di menu Print di semua status.

Untuk pekerjaan Workshop, DO yang sudah **Done** menjadi acuan **Lead Time** di invoice customer ([Bab 6](06-invoice.md#lead-time)). Karena itu, selesaikan Approve DO setelah barang terkirim.

> Catatan: PI tidak membuat DO. DO hanya terbentuk dari DI.

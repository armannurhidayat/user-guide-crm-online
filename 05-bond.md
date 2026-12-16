# 5. Bond (Surat Jaminan)

**Tujuan:** mengajukan penerbitan surat jaminan bank (Bond).
**Menu:** **Sales › Bond › Bond**. Untuk melihat per tipe, pilih **Group By › Type Bond**. Bond tidak dibuat manual dari daftar ini.
**Hak akses Bond ([matriks akses](00-pendahuluan.md#03-peran-dan-hak-akses)):** Sales Engineer **C**; Manager Sales **A**; Sales Support SPV **R**; verifikasi oleh Finance.

![Daftar Bond](images/05-bond/01-bond-list.png)

## Tiga tipe Bond & dari mana dibuat

Bond selalu dibuat dengan tombol di dokumen asalnya. Setiap tipe hanya bisa dibuat sekali per Radar atau per WOR.

| Tipe | Purpose otomatis | Dibuat dari | Tombol | Syarat |
|---|---|---|---|---|
| **Bid** | JAMINAN PENAWARAN | Radar | **Create Bid Bond** | Radar belum Win/Lost/Cancelled/No Quote. Butuh grup *Create Doc Bid Bond*. Sekali per Radar |
| **Performance** | JAMINAN PELAKSANAAN | WOR Draft atau WOR (No Start/In Progress) | **Create Performance Bond** | Butuh grup *Sales SF Module / User*. Sekali per WOR |
| **Maintenance** | JAMINAN PEMELIHARAAN | WOR (Finished/Completed) | **Create Maintenance Bond** | Butuh grup *Sales SF Module / User*. Sekali per WOR |

Setelah konfirmasi, muncul pesan seperti *"Performance Bond document with no 0009/BG-SM/1226 has been created"*. Bond bisa dibuka lewat smart button di dokumen asalnya.

## Mengisi form Bond (Draft)

![Form Bond Draft](images/05-bond/02-bond-form-draft.png)

| Field | Keterangan |
|---|---|
| Purpose, Subject, Recipient, Address, WOR | Terisi otomatis dari dokumen asal |
| **Basis for Issuance*** | Dasar penerbitan, misalnya nomor dan tanggal PO |
| **Validity Period*** | Masa berlaku jaminan (dari – sampai). Wajib di Draft. Kalau kosong, Confirm/Save ditolak dengan pesan *Invalid fields: Validity From, Validity To* |
| **Amount*** | Nilai jaminan. **In Words** (terbilang) terisi otomatis |
| Applicant | Pemohon |
| **Ref Bank / Format Bank / Format Customer / Letter of Authenticity*** | Yes/No. Kalau memilih "Yes" (termasuk di Provide Date), catatannya otomatis ditambahkan di **Note** |
| **Provide Date*** + Date | Tanggal paling lambat jaminan harus tersedia |
| **Contact Person** | **Name***, Telp, Email, Job Position dari pihak customer |
| Tab **Attachments** | **Wajib** diisi sebelum Confirm. Kalau kosong, muncul pesan *"You need to attach the required document to proceed."* |

## Approval

```
Draft (Sales Engineer) → Manager (Manager Sales) → Verificator (Finance) → Done
```

| Stage | Dikerjakan oleh | Grup akses yang dicek |
|---|---|---|
| Draft | Sales Engineer | Sales Radar Module / Editor |
| Manager | Manager Sales | Sales SF Module / Manager |
| Verificator | Finance | Sales Bank Guarantee Module / Verifikasi |

![Bond Done](images/05-bond/03-bond-done.png)

- Di stage Manager dan Verificator ada tombol **Cancel** untuk mengembalikan Bond ke stage sebelumnya.
- Setelah Done, Finance memproses penerbitan jaminan ke bank (BG Detail) dari modul Finance.
- **Generate Bond**: tombol ini muncul di Bond **Done yang sudah kedaluwarsa** (Validity To sebelum hari ini, atau kosong). Tombol ini membuat Bond Draft baru dari Bond lama. Tanggal berlaku, nilai, pilihan Yes/No, dan lampiran dikosongkan. Muncul pesan *"Document with no … has been created"*.
- **Print**: lihat [Bab 9](09-print-dokumen.md).

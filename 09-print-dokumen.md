# 9. Print Dokumen

Ada dua cara mencetak dokumen:
- Klik menu **Print** (ikon printer di kanan atas form).
- Klik tombol khusus, misalnya *Print SPH*, *Preview*, atau *Print*.

Hasilnya ada dua bentuk:
- **HTML**: halaman yang terbuka di browser. Cetak dengan Ctrl + P (Windows) atau Cmd + P (Mac).
- **PDF**: file yang langsung diunduh.

| Dokumen | Dari mana | Isi utama |
|---|---|---|
| **SPH** (HTML) | Radar (Quotation) › Print SPH › Save & Print Preview | Penawaran harga: scope, term & condition, price schedule |
| **SPH KSO** (HTML) | SPH › Print › SPH KSO | Versi SPH untuk customer KSO |
| **SF Print Out** (PDF) | SF › Print | Rincian harga jual dan margin, ditambah tanda tangan approver |
| **WOR** (HTML) | Daftar WOR › Preview, atau WOR › Print | Work Order Release: data job, scope, dokumen, kurva-S |
| **WOR Draft** (PDF) | WOR Draft › Print › WOR Draft | Data WOR Draft, equipment, invoice plan, scope, budget, dokumen |
| **Bond** (HTML) | Bond › Print | Surat permohonan jaminan |
| **PI** (HTML) | PI (Done) › tombol Print, atau menu Print › PI (Pickup Instruction) | Pick up Instruction |
| **Delivery Instruction** (PDF) | DI (Done) › tombol Print, atau menu Print › Delivery Instruction | Instruksi kirim dan detail barang |
| **Delivery Order (Download)** (PDF) | DO › menu Print › Download | Surat jalan dan kotak tanda tangan |

## SPH
Screenshot di bawah hanya menampilkan halaman penawaran. Setelah halaman ini, print SPH juga memuat *Ketentuan dan Persyaratan Umum Customer PT Taka Turbomachinery Indonesia* (beberapa halaman).

![Print SPH](images/09-print/01-print-sph.png)

## SF Print Out
![Print SF](images/09-print/02-print-sf.png)

## WOR (Work Order Release)
![Print WOR](images/09-print/03-print-wor.png)

> Menu Print di WOR hanya berisi **WOR**. Print bawaan Odoo *Quotation / Order* sudah dihapus dari menu. *PRO-FORMA Invoice* hanya muncul untuk user dengan grup akses khusus (*Technical / Pro-forma Invoices*). Saat ini tidak ada user yang punya grup itu.

## WOR Draft
Klik **WOR Draft › Print › WOR Draft**. Sistem mengunduh PDF `WOR Draft - <nomor>.pdf`. Tampilannya sama seperti print WOR. Isinya:
- bagian atas: nomor, Radar, customer, PO/SPK, tanggal order/delivery, durasi, man hours/days, TKDN, Price Total, method,
- tabel **Equipment**,
- **Invoice Plan** (dengan total),
- **General Work Scope**,
- **Note**,
- **Budget** (hanya baris yang punya nilai, dengan total),
- **Document Support**.

Print ini bisa dipakai di semua stage, misalnya sebagai lampiran saat Manager Approval.

![Print WOR Draft](images/09-print/08-print-wor-draft.png)

## Bond
![Print Bond](images/09-print/04-print-bond.png)

## Pick up Instruction
Print PI punya dua kotak tanda tangan:
- **Requestor**: memakai gambar tanda tangan Sales di **Employee › Signature**.
- **Received by Logistic Supervisor**: memakai tanda tangan elektronik dari user yang meng-Confirm stage Approve (WH Chief). Gambarnya juga diambil dari **Employee › Signature** milik WH Chief.

Lihat juga [Bab 0.4](00-pendahuluan.md#04-aturan-umum-yang-berlaku-di-banyak-dokumen).
![Print PI](images/09-print/05-print-pi.png)

## Delivery Instruction
![Print DI](images/09-print/06-print-di.png)

## Delivery Order
![Print DO](images/09-print/07-print-do.png)

> Radar tidak punya print. Print bawaan sistem untuk Radar sudah dihapus dari menu Print, karena isinya hanya data teknis.

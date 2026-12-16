# 12. FAQ & Daftar Pesan Error

## Pertanyaan umum

**Tombol Confirm tidak muncul.**
Tombol Confirm hanya tampil kalau dua syarat terpenuhi. Pertama, stage (tahap dokumen) itu mengizinkan Confirm (*Allow Confirm*). Kedua, Anda punya grup akses yang terdaftar di stage tersebut. Radar tidak memakai daftar grup per stage. Minta admin memeriksa pengaturan stage dan grup akses Anda ([Bab 11](11-konfigurasi.md#111-stage--approval)). Daftar grup per tugas ada di [Bab 0.3](00-pendahuluan.md#03-peran-dan-hak-akses).

**Saya tidak bisa mengubah isian.**
Sebagian besar field terkunci setelah stage awal. Untuk memperbaikinya, klik **Correction**, lalu **Reset To Draft**.

**Radar tidak pindah ke Quotation.**
Radar pindah otomatis saat dokumen harga di-**Send To Quotation**:
- Type Normal: SF yang sudah Done.
- Type Internal/Warranty: PC yang sudah Done.

**WOR tidak bisa dibuat manual.**
Benar. WOR selalu terbentuk saat WOR Draft di-Confirm di stage **Budgeting**.

**WOR masih No Start padahal pekerjaan sudah mulai.**
Status WOR mengikuti Project. Confirm Project ke **In Progress**.

**No. Jobs WOR tidak muncul saat membuat DI.**
DI hanya bisa memakai WOR berstatus **Finished** (bukan Completed/Closed) atau WOR kategori **Trading**. Untuk kirim barang ke vendor, pilih Type **Vendor**.

**DO tidak terbentuk.**
DO hanya dibuat dari DI, saat stage Logistic Approval di-Confirm (DI masuk In Progress). PI tidak membuat DO.

**Dashboard WOR kosong.**
Isi dashboard tergantung peran Anda:
- Sales Engineer hanya melihat WOR dengan Sales = dirinya.
- Manager Sales melihat WOR departemennya.
- Direksi melihat semua WOR.

Pastikan juga field **Sales** di WOR sudah terisi. Filter **Day** saat ini selalu kosong ([Bab 13](13-monitoring-wor-sales.md)).

**Manager Sales: Dashboard Radar/WOR menampilkan error "column … department_id does not exist".**
Ini masalah di sistem, bukan kesalahan Anda. Sementara ini, pakai menu daftar Radar/WOR dengan filter Sales. Laporkan ke tim IT ([Lampiran 2](lampiran-catatan-temuan.md#akses-user-vs-matriks-akess-all-userxlsx)).

**Angka Dashboard WOR berbeda dengan Excel WOR By Salesman.**
Dashboard menghitung bulan dari tanggal WOR dibuat. Excel menghitung bulan dari Order Date dan menjumlahkan Unit Price baris WOR. Lihat tabel perbandingan di [Bab 13.3](13-monitoring-wor-sales.md#133-kenapa-angka-dashboard-dan-excel-bisa-berbeda).

## Daftar pesan error

| Pesan | Di mana | Penyebab / solusi |
|---|---|---|
| You do not have access to create Radar. | Radar › New | Anda tidak punya hak membuat Radar (khusus Sales Engineer, grup *Sales Radar Module / Editor*). Hubungi admin |
| Please select one planned opportunity first. / Please select only one planned opportunity. | Radar › New › pop-up Select Planned Opportunity › Create Plan Radar | Centang tepat satu baris |
| Unplan radar cannot be created because the projection plan for year … has not been created yet. | Create Unplan Radar | RKAP tahun berjalan belum ada. Minta RKAP Manager membuatnya |
| There is no Sales Activity record for stage 'Prospecting'… | Send To Inquiry | Tambahkan Sales Activity |
| Equipment is still empty, please fill it in first. | Send To Inquiry | Isi tab Equipment |
| Please upload all required documents in the RKS/KAK/TOR/SOW tab… | Send To Inquiry | Upload dokumen wajib |
| (Jendela) Check Attachment | Print SPH / Win | Masih ada Document Support yang kosong. Klik Send Notification untuk mengingatkan PIC |
| Please select the reason why this radar has won. / Please select the reason why this radar has lost. | Create Analysis | Pilih Reason Win/Lost |
| User signature is not defined. | Confirm SOW/PC/SF/PI/DI | Isi Preferences › Signature |
| Rate harap di update… / There is no … rate for today yet… / Kurs is not today's … rate… | Confirm PC (Material Import) | Pilih Currency, lalu klik Get Rate. Kalau kurs hari ini belum ada di sistem, minta Finance mengisinya dulu |
| Please complete the PC document process first… | Confirm SF | Selesaikan PC dulu sampai Done |
| Radar stage 'Quotation' not found… | Send To Quotation | Pengaturan stage Radar bermasalah. Hubungi admin |
| Jumlah presentasi Termin … melebihi … | Invoice Plan | Total persentase termin lebih dari 100 |
| The Period must not be empty before proceeding to create WOR. | Confirm Budgeting (WOR Draft) | Isi Order Date dan Delivery Date (hanya bisa diubah di stage Draft) |
| Job already exists; duplicate Job are not allowed. | Simpan WOR Draft | Nomor job sudah dipakai WOR Draft lain. Pakai nomor lain |
| Pastikan progress semua task sudah selesai… | Confirm Project (In Progress → Done) | Semua task harus 100% |
| You need to attach the required document to proceed. | Confirm Bond | Lampirkan dokumen di tab Attachments |
| Invalid fields: Validity From, Validity To | Simpan/Confirm Bond (Draft) | Isi Validity Period (dari – sampai) |
| The PC … cannot be confirmed at the … stage. | Confirm PC dari luar form (proses otomatis/integrasi) saat PC di stage Done, Correction, atau Cancel | PC di stage itu memang tidak bisa di-Confirm |
| Belum ada Document Support yang sudah di-upload ke DMS… | Schedule Invoice | Upload dokumen lewat WOR Document |
| Invoice tidak boleh dilompati… | Schedule Invoice | Jadwalkan termin secara berurutan |
| Termin ini sudah dibuat invoice. / …tidak bisa di-correction. | Tombol INVOICE di Invoice Plan / Correction di Schedule Invoice | Termin sudah ditagih. Termin itu tidak bisa dijadwalkan ulang atau di-correction |
| The invoice has not yet been billed 100%… | WOR › Closed | Tagih semua termin dulu |
| Invalid fields: PIC Logistic, Logistic Note | PI Logistic Approval | Kedua field wajib diisi (tidak berlaku untuk PI Send by Customer) |
| PIC Logistic and Logistic Note are required at the Logistic Approval stage. | PI Confirm | Sama seperti di atas |
| Attachment is required at the In Progress stage. | PI In Progress | Lampirkan bukti penjemputan |
| Attachment is mandatory on Delivery Instruction… | Simpan DI | Lampirkan dokumen di tab Attachments |
| Goods Receipt X is already used on another Delivery Instruction. | DI Trading | GR itu sudah dipakai DI lain. Pilih GR lain |
| Cannot delete non draft record! Make sure that the Stage draft flag is checked. | Hapus dokumen | Dokumen hanya bisa dihapus di stage Draft |
| Equipment with name "X" already exists. | Master Equipment | Nama equipment sudah dipakai. Pakai nama lain |

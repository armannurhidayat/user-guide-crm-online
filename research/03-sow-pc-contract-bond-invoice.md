# Riset: SOW, PC, Contracts LTSA, Bond, Invoicing (ringkasan laporan agent)

## Alur
Radar Prospecting --Confirm--> SOW otomatis (Project > Scope Of Work) -> approval SOW -> Done -> Generate PC (wizard Assigned To) -> approval PC (tier nilai) -> Done -> Send To Quotation (Inquiry Req = PC) / Create SF (Inquiry Req = SF) -> Radar Quotation -> Win -> WOR Draft / Contract / Bond -> WOR Invoice Plan -> Schedule Invoice -> Create Invoice -> Lead Time (BAST).
Nomor: 0001/PC/MMYY, /SOW/MMYY, /CTR/MMYY, /BG-SM/MMYY.

## Menu
- Sales / Production Cost (PC) (list tanpa New)
- Sales / Contracts / Contracts LTSA, Radar Resume
- Sales / Bond / Bond (model vit.bank_guarantee, group by type)
- Sales / To Invoice / WOR To Invoice (MENU PARENT INAKTIF di DB)
- App Schedule Invoice (group Verifikasi) = jalur invoice sebenarnya
- Project / Scope Of Work (SOW)
- Konfigurasi (group_system): PC Stage, Customs Clearance Rate, Contract Stage, Type Contract, Bond Stage, Termin

## SOW (vit.sow)
Dibuat otomatis saat Radar dikonfirmasi dari Prospecting (Draft). Job Internal = Yes -> overhead "Overhead Ditangguhkan".
Assigned To (wajib di Draft; user Assignment Type SOW/Both). Tab: Labour (Import/Export Excel/Clear Task), Material, Equipment, Subcontractor, Overhead, Attachment. Smart button PC, Radar.
Stage: Draft(SOW User) -> Engineering SPV (hanya Access Rights!) -> Engineer Manager -> PPIC SPV -> B&P Manager -> Pricing & Sales Estimator SPV -> Done ; Correction, Cancel.
Tombol: Confirm, Cancel(->Correction), Reset To Draft, Revision, Generate PC (Done; konfirmasi "Are you sure you want to create PC document from this SOW document?"; "PC document with no X has been created"). Send Back/No Quote: group kosong -> tersembunyi.

## PC (vit.production_cost)
Header: PC No, Date, Original PC, Radar, Customer (wajib), Description, Agent, Assigned To, Estimator (otomatis user yang confirm dari Draft), End User (KSO). Grid hanya edit di Draft.
Tab: Labour (Man Power: Shop Rate, Safety Factor; Man Power Summary; Labour Task; Task Summary), Material (Material Local & Material Import; Import/Export Excel; Komponen Biaya LC: Total Material LC, Discount %, Currency + Get Rate + Rate Date, Delivery Time (bulan, wajib), Hedging Kurs, Biaya Penerbitan, Biaya Akseptasi, Swift; Total Material Local (IDR), Total Material Import (IDR), Total Biaya Material), Equipment (Unit Cost, Safety Factor), Subcontractor, Overhead (Overhead Summary Worksheet; tambah baris di Draft; Customs Clearance otomatis = Total Material Import x rate Bea Masuk 5% + PPN 11% + PPh22 7.5%), Miscellaneous (Cost Of Finance: Percent, Month).
Total Summary Worksheet: Total Labour Manpower/Hours, Material, Equipment, Subcontractor, Overhead, Miscellaneous, Total COGS, Average Safety Factor. Smart button SF, Radar.
Stage: Draft(10) -> SPV Pricing & Sales Estimator(20) -> Sales Engineer(30) -> Manager Sales(50) -> T&E Director(60) -> F&A Director(70) -> President Director(80) -> Done(90); Correction(100), Cancel(110).
Approval nilai Total COGS: Manager Sales 0-249.999.999; T&E 250jt-499.999.999; F&A 500jt-999.999.999; Presdir >= 1M -> langsung Done jika COGS dalam range stage itu.
Validasi keluar Draft bila ada Material Import: "Rate harap di update. Please choose the Currency and click Get Rate." / "Kurs is not today's %s rate. Please click Get Rate before confirming."
E-sign tiap Confirm. Tombol: Correction (wizard Reason, Remarks -> Correction), Reset To Draft, Revision (Done/Cancel; copy -> <no>/REV.n), Create Sf (Done, Inquiry Req = SF), Send To Quotation (Done, Inquiry Req = PC; "Are you sure you want to create Quotation with this PC?"; Radar -> Quotation). Print Excel: tidak aktif (Allow Print off).
No Quote dari SOW: Radar -> No Quote; SOW/PC/SF -> Cancel; email Sales.

## Contracts LTSA (vit.contracts)
Dari Radar tombol Create Contract (Radar Win + Type Radar Allow Create Contract; DI DB TIDAK ADA type yang allow -> tombol tidak muncul). Wizard: Contract Reference. Dibuat langsung stage Released.
Field: Type Contract, Customer, Radar Reference, Contract Reference, Contract Value, Duration, Period, Sales In Charge. Tab: Progress Jobs (Calculate; per tahun Total PC, PC Usage, Total SF, SF Usage, Revenue Target, Total WOR, Deviation %), Summary WOR, Addendum Contract.
Stage: Draft -> Confirm -> Released -> Closed. Addendum (Released): Add Value, Add Duration, Add Date, Add Attach (wajib) -> revisi baru stage Confirm, versi lama diarsipkan. Print "Contract LTSA". Cron reminder 180 & 90 hari sebelum habis ke Sales In Charge + atasan.

## Bond (vit.bank_guarantee)
Tipe: Bid (dari Radar tombol Create Bid Bond; stage belum Win/Lost/Cancelled/No Quote; group Radar Create Doc), Performance (WOR Draft / WOR No Start-In Progress; tombol Create Performance Bond; group SF User), Maintenance (WOR Finished/Completed; Create Maintenance Bond). Prefill purpose JAMINAN PENAWARAN / PELAKSANAAN / PEMELIHARAAN.
Form wajib: Purpose, Basis for Issuance, Subject, Address, Validity From/To, Amount, Contact Person, Ref Bank, Format Bank, Format Customer, Letter of Authenticity, Provide Date. Otomatis: In Words (terbilang), Note.
Stage: Draft (Radar Editor) -> Manager (Radar Manager) -> Verificator (Verifikasi) -> Done. Generate Bond (Done & expired). Print "Bond". Cron Bond Expiry Reminder (30/14 hari) INAKTIF. Finance: Create BG (vit_bg) setelah Done.

## Invoicing
Invoice Plan tab (WOR Draft & WOR): Termin, Description, Target Progress, Duration, Persentase, Amount, Total, Document, Actual Progress, State, tombol Invoice. Total % <= 100.
Tombol Invoice -> pop-up Schedule Invoice: pilih Document (Document Support yang sudah di-upload ke DMS; jika belum: "Belum ada Document Support yang sudah di-upload ke DMS..."); termin tidak boleh dilompati ("Invoice tidak boleh dilompati: …"). -> line Scheduled.
App Schedule Invoice (Verifikasi/AR): Correction ("Batalkan schedule invoice ini dan kembalikan ke Sales untuk diperbaiki?"), smart button DMS Record, Action > Create Invoice (Journal, Invoice Date) -> customer invoice, plan Invoiced. Setting target check aktif: Ready Invoice butuh attachment & Actual Progress >= Target.
Lead Time (days) di invoice = Invoice Date - tanggal upload BAST.

## Catatan konfigurasi saat ini (flag di guide)
To Invoice & PC View Only menu inaktif; PC Print nonaktif; Create Contract tidak muncul; Bond cron inaktif; SOW Engineering SPV hanya Access Rights; SOW Send Back/No Quote group kosong; PC Confirm perlu e-signature.


> **Update 14-12-2026:** Lead Time kini Onsite (Detasering dicentang) = tanggal upload BAST; Workshop (tidak dicentang / WOR tanpa Radar) = Date DO yang Done. Lihat 06-invoice.md.

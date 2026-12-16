# Riset: WOR Draft & WOR (ringkasan laporan agent; path relatif addons/taka)

## Istilah
- WOR Draft = vit.wor_request (label lama "WOR Request"). Nomor = 2 digit tahun + 3 digit (mis. 26001); WOR memakai nomor yang sama.
- WOR = sale.order, judul print "Work Order Release".
- is_urgent = otomatis True jika dibuat manual (tanpa Radar).

## Menu
- Sales > WOR > WOR Draft (domain stage != Done; group DB: Radar Editor, Radar Manager, WOR Request User)
- Sales > WOR > WOR (state != draft, list tanpa tombol New)
- Sales > To Invoice > WOR To Invoice
- Commercial Documents > WOR Document (upload dokumen oleh PIC)
- Sales > Configuration > WOR > WOR Request Stage / WOR Notification / WOR Page Configuration; Termin
- Sales > Reporting > WOR By Salesman (Excel)
- Master: Radar > Master Data > Equipment (wajib Tag Number, Year, Model Type, Rotation, Power, Customer, Category, Manufacturer), Customer, dll.

## Cara WOR Draft dibuat
1. Radar tombol Win (stage Quotation; konfirmasi "Are you sure you want to mark this quotation as win?"; cek attachment wajib via wizard Check Attachment) -> stage Win -> jika Type Radar "Allow Create Wor2" (Normal, Warranty, Internal = True) otomatis action_create_wor_request. Disalin: customer, sales, agent, desc, priority, period, category, method, TKDN, man hours/days (PC), price total (SF Final Total Selling / dari SPH, 0 untuk LTSA), note & scope (SPH), equipment, scope (task PC), budget. Radar punya smart button "WOR Draft".
2. Manual/urgent: Sales > WOR > WOR Draft > New (Type Radar wajib).
3. Warranty: WOR (Warranty/Done) -> Create SOW Warranty -> PC Warranty Done -> WOR Draft otomatis (banner Warranty Notice).
4. CAP release; 5. SF Addendum (Create New WOR = Yes) -> Released.

## Field WOR Draft
Kiri: Radar (ro), Type Radar (urgent), Customer (wajib), End User (wajib jika KSO), PO/SPK/LOI/RKS No, Description (wajib), Category & Priority (edit hanya urgent), Sales (ro), Agent.
Kanan: Is Urgent, Method, Duration (days, wajib), Order Date & Delivery Date (Delivery = Order + Duration), Man Hours, Man Days, TKDN (wajib) & % TKDN, Currency, Price Total (hidden LTSA).
Tab: Price List (Trading; Export/Import Excel), Equipment (equipment customer; Qty wajib), Invoice Plan (Termin, Description, Target Progress, Duration, %, Amount; total % > 100 diblok; hidden utk LTSA/Internal/Trading/Internal Job), Budgeting (planned amount; urgent: editable), Document Support (Document Type, Date Request, PIC Document, Date Upload, Preview), RKS/KAK/TOR/SOW, Scope Of Works (HTML), Notes.

## Stage WOR Draft
10 Draft (Radar Editor, Access Rights) -> 20 Manager Approval (Radar Manager; Confirm/Correction; budget lines dibuat) -> 30 Budgeting (Pricing & Sales Estimator SPV; Confirm = WOR dibuat) -> 40 Done ; 50 Correction (Cancel, Reset To Draft) ; 60 Cancel.
Tombol: Confirm ("Are you sure you want to Confirm this document?"), Correction (wizard "Reason for cancellation", Remarks), Cancel ("Are you sure you want to Cancel this document?"), Reset To Draft, Create Performance Bond (SF User). Create WOR manual tidak tampil (tidak ada stage allow_create_wor). Delete hanya Draft.
Validasi: "Job already exists; duplicate Job are not allowed."; "The Period must not be empty before proceeding to create WOR."; dll.
Saat Done: draft urgent tanpa Radar -> Radar otomatis stage Win (Unplanned Opportunity di Projection Plan tahun itu).

## Confirm di Budgeting membuat
1. Produk jasa (nama = deskripsi, kode = nomor, UoM LOT)
2. WOR (sale.order) state No Start (sent), nomor sama, 1 line qty 1 harga Price Total + PPN; Document Support, RKS, Invoice Plan dipindah ke WOR
3. Project (nama = nomor WOR), task PC dipindah; analytic account ke WOR
4. Performance Bond draft dikaitkan ke WOR
5. Budget "BUDGET <WOR>" otomatis confirm & validate
Pesan: "WOR document with no … has been created". Smart button Budgets, WOR, Performance Bond.

## Notifikasi (vit_wor_urgent_radar)
WOR Notification: T&E (Once saat WOR Draft dibuat, email "[WOR Baru] WOR URGENT|WOR <no>") dan Sales (Daily sampai Done; cron 08:00 WIB "WOR Urgent: Daily Reminder"; email "[Reminder] … <no>" + To-Do "WOR Draft belum Done").

## WOR (sale.order)
List: WOR No, Date, Customer, Desc, Agent, Sales, Closing Date, Total Price, Total Invoice, By %, State, tombol Preview. Filter: Draft, No Start, In Progress, Finished, Cancelled, Hold, Warranty, Closed.
Header: Radar, Customer, PO/SPK/LOI/RKS No (wajib), Description, Category, Priority, Qty/UoM/Price Total, Order/Delivery Date (edit di No Start), Duration, Man Days/Hours, TKDN, Performance (wajib di No Start), Maintenance.
Tab: Price List (Trading), Equipment, Invoice Plan (tombol Invoice per termin -> wizard Schedule Invoice; "Termin ini sudah dibuat invoice."), Warranty, Scope Of Work, Document Support, RKS/KAK/TOR/SOW, Schedule (task project), Total Hours Summary, Note. Visibilitas tab/tombol diatur WOR Page Configuration per group.
State: No Start (sent) -> In Progress (otomatis saat Project dikonfirmasi ke stage In Progress) -> Finished (otomatis saat Project Done; semua task 100%) -> Completed (tombol Completed) -> Closed (tombol Closed; wajib invoice 100%: "The invoice has not yet been billed 100% of the Purchase Order amount."). Juga Warranty, Hold/Resume, Cancelled.
Tombol lain: Update (In Progress) -> wizard WOR Findings: Modify WOR / Addendum (Finding Memo -> SOW -> PC -> SF) / SF Addendum (Max 10%; Create New WOR); Create Invoice (wajib dokumen pendukung: "You cannot create an Invoice before attaching the supporting documents..."; invoice menampilkan Lead Time = Invoice Date - upload BAST); Create Performance Bond (No Start/In Progress), Create Maintenance Bond (Finished/Completed); Create SOW Warranty; Start Installing (Warranty).
Smart button: DI/SPPB, PI/SPPB, Memo, Performance/Maintenance Bond, SOW Warranty.
Print WOR (Preview): Work Order Release: header (WOR Number, Priority, Value, Sales, Description, Category, Customer, Date Order, Address, Date Delivery, Contact Person, Equipment, Status, Qty, Man Hours/Days), General Work Scope, Note, Document Support, S-Curve Target vs Actual.
WOR Document (Commercial Documents): non-admin hanya melihat dokumen yang PIC job-nya = job dia; filter default "No File Attached"; tombol Preview, Upload (PIC), Download; PIC per tipe: ARR/FIR/SIR = NDT Inspector; BAS/CST = Customer Relation & Tender Administrator; BAP = PPIC Supervisor; BAST = Customer Service; MB/PB/SI = Finance Supervisor.

## Siapa melakukan apa
Sales (Radar Editor): buat & isi draft, Confirm dari Draft. Sales Manager (Radar Manager): approve Manager Approval/Correction. Pricing & Sales Estimator SPV: Budgeting -> WOR/Project/Budget. SF User: Bond, warranty, installing. Commercial/Verifikasi: tombol state WOR & invoice. PIC dokumen: upload.
Record rule: Radar Editor hanya melihat draft/WOR miliknya; Radar Manager per departemen.


> **Update 14-12-2026:** Lead Time kini Onsite (Detasering dicentang) = tanggal upload BAST; Workshop (tidak dicentang / WOR tanpa Radar) = Date DO yang Done. Lihat 06-invoice.md.

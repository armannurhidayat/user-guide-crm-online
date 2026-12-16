# Riset: Radar, Projection Plan, SF, Dashboard (ringkasan laporan agent)

## Alur
Projection Plan (RKAP) line --[New > Create Plan Radar / Create Unplan Radar]--> RADAR Prospecting --[Send To Inquiry]--> Inquiry (SOW Draft otomatis) -> SOW -> PC --[Create Sf]--> SF --approval--> SF Done --[Send To Quotation]--> RADAR Quotation (Type Inquiry Req = PC: PC Done --[Send To Quotation]-->) --[Win]--> Win + WOR Draft otomatis + Radar Resume (wizard analysis) | [Lost] | [Postponed] | [No Quote].
Nomor Radar 0001/RAD/MMYY.

## Menu
Radar (app; Settings, Radar Editor, Radar Viewer) > Radar > Radar (kanban per stage, tanpa drag&drop) ; Selling Price Form (SF); Projection Plan; Monitoring > Monitoring Radar SOW PC SF; Master Data; Configuration (Radar Stage, Type Radar, SF Stage, dll).
My Dashboard > Dashboard Radar / Dashboard WOR / Dashboard Analysis.

## Membuat Radar
Tombol New (hanya grup Editor; lainnya "You do not have access to create Radar.") -> popup "Select Planned Opportunity" (baris projection tanpa Radar, filter Current Year):
- Create Plan Radar (pilih tepat 1 baris; "Please select one planned opportunity first.") -> salin SE, customer, end user, KSO, desc, category, tanggal, priority, method, PO value, type radar; is_planned = True.
- Create Unplan Radar -> wizard (wajib: Closing Date, Sales Engineer, Type Radar, KSO, Customer, End User jika KSO, Job Description, Priority, Category, Method, Bid Bond, TKDN; opsional SM, Duration, Period, OE Value). Error jika belum ada Projection Plan tahun ini.
Saat create: Area dari departemen sales, PIC Contact dari kontak aktif terbaru, baris attachment dibuat.

## Field Radar
Job Internal (Yes/No; Yes -> Type Internal, Category Internal JOB, Method Penunjukan Langsung), Type Radar (Normal/Warranty/Internal), Contract (jika tipe kontrak), KSO (Non KSO/KSO), Closing Date, Customer, End User (KSO), PIC Contact, Area, Agent, Desc, OE Value, Priority (ST/XT/XXT), Duration & Period, Category (Workshop Repair, Field Service, Onsite Repair, Reverse Engineering, Trading, Electrical, Others, Internal JOB), Method (Penunjukan Langsung, Tender, Beauty Contest), Pra-Qualification (Tender), Submission (Manual/E-Proc), TKDN + %, Detasering. Sales (otomatis), Industry, Department. Dari Inquiry: SOW No, PC No, Total COGS, SF No, Final Total Selling (readonly). Field terkunci setelah Prospecting.
Tab: Equipment (Qty & Dimension wajib; equipment milik customer), Competitor, Sales Activity (log), Document Support (Date Request, PIC Document (jabatan), Date Upload, Send Email/Preview), RKS/KAK/TOR/SOW (Open DMS; hanya user dengan jabatan PIC yang bisa attach).
Ribbon Win/Postponed/Lost; banner No Quote.

## Stage
20 Prospecting (draft) -> 30 Inquiry -> 40 Quotation (Print SPH) -> 50 Win ; 60 Postponed, 70 Lost, 90 Cancelled, 90 No Quote.

## Tombol
1. Sales Activity (grup Sales Activity): wizard Stage, Date, Document, Category, Remarks -> Save.
2. Send To Inquiry (Prospecting): wajib ada Sales Activity stage Prospecting ("There is no Sales Activity record for stage 'Prospecting'..."), Equipment ("Equipment is still empty, please fill it in first."), dokumen RKS/KAK/TOR/SOW ("Please upload all required documents in the RKS/KAK/TOR/SOW tab..."). Efek: Date Request, email "Radar Document Attachment Required" ke PIC, SOW Draft dibuat.
3. Inquiry -> Quotation hanya dari SF Done "Send To Quotation" ("Are you sure you want to create Quotation with this SF?") atau PC Done (Inquiry Req = PC).
4. Print SPH (Quotation): cek attachment (wizard Check Attachment) lalu buat/ambil vit.sph (subject "Quotation for <desc>", terms, task SOW, equipment, harga = SF final total) -> wizard SPH.
5. Win (Quotation; "Are you sure you want to mark this quotation as win?"): attachment kurang -> wizard Check Attachment (Send Notification ke channel Radar Announcements, email PIC, To-Do). Stage Win; WOR Draft otomatis (Allow Create WOR2); wizard Create Analysis (Reason Win: Quality/Price/Delivery Time/Safety wajib, Notes, Competitor, Competitor Price) -> Generate -> Radar Resume (Sales > Contracts > Radar Resume).
6. Lost (Reason Lost: Price/Delivery Time/Safety/Submission Failed/Administration Document/Technical Document/No Quote) -> Lost + Radar Resume.
7. Postponed. 8. No Quote (Editor; wizard Reason). 9. Cancel (Prospecting/Inquiry). 10. Back To Inquiry (Quotation; Postponed = action_bti, hapus SOW/PC/SF). 11. Create Bid Bond (grup Create Doc Bid Bond). 12. Create Contract (Win, tipe kontrak). 13. Change Sales (Manager; New Sales = Sales Engineer).
Smart button: SOW, PC, SF, WOR, WOR Draft, Contract, Bid Bond. Print "Radar".
Cron Auto Postponed (60 hari) INAKTIF.

## Type Radar
Normal: Inquiry Req SF, To Invoice, Create WOR Draft. Warranty: PC, Nothing to Invoice. Internal: PC, Nothing to Invoice.

## SF (Selling Price Form)
Menu Radar > Radar > Selling Price Form (SF). Dibuat dari PC Done "Create Sf" (Inquiry Req = SF). Stage: Draft (SF User) -> Manager Sales (0-499.999.999; SF Manager) -> S&M Director (500jt-999.999.999) -> President Director (>=1M) -> Done; Correction, Cancel. Lompat ke Done jika Final Margin % >= 30% dan total dalam range stage. Confirm error jika PC belum Done: "Please complete the PC document process first...". Tombol Correction, Reset To Draft, Revision (REV.n), Set Goal (goal seek) & Calculate (Draft), Send To Quotation (Done). Print "SF Print Out". E-sign.

## Projection Plan (RKAP)
Radar > Projection Plan. Header Year (unik; nama "RKAP <year>"), Description, total PO Value Planned/UnPlan/Released. Tombol Import Excel/Export Excel (RKAP Manager), Check & Update. Tab Planned Opportunities (SE, KSO, Type Radar, Customer/End User ✔/✖, CAT, Job Description, Method, Priority, PO Value + PO Released (Actual), WOR Release (Actual), Duration, Delivery (Actual), Invoiced (Actual), State, Radar) & Unplanned Opportunities. State line: Draft (tanpa Radar), Process (Prospecting/Inquiry/Quotation), Win, Lost, Postponed, No-Quote, Cancelled. Wizard Change Sales Engineer.

## Dashboard
- Dashboard Radar (My Dashboard): filter Day/Week/Month/Year/Custom; tabel jumlah per stage & Total Value per Sales; per bulan; heatmap Sales vs Month; klik sel -> list Radar. Cakupan: Direktur semua, SF Manager departemennya, Editor miliknya.
- Dashboard WOR: WOR Summary by Sales/Month, Sales vs Month, Revenue Invoice; status Not Start, In Progress, Finished, Completed, Hold, Closed.
- Dashboard Analysis: rekap tender, Win vs Lost, top equipment.
- Monitoring Radar SOW PC SF: wizard periode -> Excel.

## Grup
Radar User (read only), Manager (full, Change Sales, approve WOR Draft), Editor (full miliknya, New Radar, No Quote), Viewer (read), Sales Activity, Create Doc Bid Bond; SF User/Manager/Director Sales Marketing/President Director; RKAP User/Manager.

# Riset: PI / DI / DO / Goods Receipt / Document Hand Over / e-sign / Konfigurasi
(ringkasan laporan agent; path relatif ke addons/taka)

## Poin kunci
1. PI/DI dibuat dari app Instruction (tombol Create PI/DI di WOR di-hide `invisible=1`: vit_sales_pi_inherit/view/wor.xml:13, vit_sales_di_inherit/view/wor.xml:23). WOR hanya punya smart button PI/SPPB & DI/SPPB.
2. DO otomatis hanya dari DI: masuk In Progress (allow_delivery) -> action_delivery (vit_sales_di_inherit/model/di.py:206-215). PI tidak membuat DO (tidak ada stage PI allow_delivery).
3. Tombol Cancel di-hide; jalur mundur = Correction (hanya stage Approve) -> stage Correction -> Reset To Draft.
4. Confirm hanya tampil jika stage punya Groups dan user anggota group.
5. Setiap Confirm membuat e-sign; user wajib isi Preferences > Signature, kalau tidak: "User signature is not defined." (vit_esign_base/model/esign_mixin.py:41)
6. Print hanya tampil di Done.

## Menu
- Instruction > Instruction > Delivery Instruction (DI) / Pickup Instruction (PI)
- Inventory > Operations > Shipping > Delivery (DO, create:False)
- Sales > Configuration > Delivery and Pickup > Document Hand Over / Stage DI / Stage PI (group_system)

## PI (vit.pi) nomor 001/PI/MMYY
Field: Category Type (Pickup by Taka/Send by Customer, wajib Draft; Send by Customer = field wajib jadi opsional, cek logistik dilewati); Type (Vendor/Customer, default Customer, Vendor mengosongkan WOR); WOR (state sent/sale, isi Goods Name & Pick up Place); Vendor (supplier, wajib bila Vendor & Draft & bukan Send by Customer); Customer (dari WOR, Is Customer); Date, Requested Pick up Date, Requestor Name, Pick up Place (wajib kecuali Send by Customer); Goods Name; PO/SPK/LOI/RKS/SPMK No (dari WOR); Document Hand Over (tags, wajib kecuali SbC) + Document Name; Cargo Dimension, Weight (wajib di Draft kecuali SbC); Remark; Need Taka Logistic Man power (Yes/No, wajib kecuali SbC); Purpose (tampil jika Yes, wajib Draft); PIC Logistic (edit+wajib di Logistic Approval); section Customer In Charge: Name (kontak customer), Address, WA/Phone (wajib Draft), Email Address.
Tab: Attachments (wajib di In Progress kecuali SbC), Logistic Note (edit+wajib di Logistic Approval). Chatter.
Stage: 10 Draft (Radar Editor) -> 20 Approve (WH Chief, Access Rights; ada Correction) -> 23 Logistic Approval (SPV Logistik PI; error "PIC Logistic and Logistic Note are required at the Logistic Approval stage.") -> 26 In Progress (SPV Logistik; error "Attachment is required at the In Progress stage.") -> 30 Done (Print) ; 99 Correction (Reset To Draft).
Tombol: Confirm (stage berikutnya + e-sign), Correction (wizard Reason for Correction, Remarks wajib, ke chatter), Reset To Draft (konfirmasi "Are you sure you want to reset to Draft?"), Print (Done). Delete hanya Draft ("Cannot delete non draft record!").
Smart button Delivery (DO dari PI). WOR: smart button PI/SPPB.
Print PI (HTML): header PT. TAKA TURBOMACHINERY INDONESIA; "PICK UP INSTRUCTION (PI)" No/Date; baris Requested Pick up Date, Requestor, Pickup Place, Goods Name, PO/SPK/LOI/RKS, WOR, Cargo Dimension, Weight (KG), Receiver, WA/Phone, PIC Email, Note; Checklist Document Hand Over to Logistic; Need Taka Logistic Man power Yes/No + Purpose; tanda tangan: Requestor = tanda tangan Sales (employee Radar sales), Received by Logistic Supervisor = e-sign saat stage Approve; footer FMP-08/02 Rev 2.

## DI (vit.di) nomor 0001/DI/MMYY
Field: Type (Vendor/Customer); No. Jobs (wajib bila Customer; hanya WOR kategori Trading atau state done; isi Goods Name & Address); Vendor (wajib bila Vendor); Date (readonly); Requested Delivery Date (wajib); Requestor (readonly); Destination Place/Customer (readonly, dari No. Jobs); Expected time of Arrival (wajib); Goods Name; PO/SPK/LOI/RKS No; Document Hand Over (wajib) + Document Name; Need Taka Logistic Man power (Yes/No); Purpose (tampil+wajib bila Yes); Category & Goods Receipt (Trading); Remark; Receiver: Receiver Name (wajib, kontak customer), Receipt Address, WA/Phone (wajib Draft), PIC Email.
Tab Detail Lines (Code, Product, Desc, Qty, UoM; Import Lines xlsx: Code|Product|Description|Qty|UoM, Export Lines). Tab Attachments: WAJIB saat Draft disimpan: "Attachment is mandatory on Delivery Instruction. Please upload at least one attachment."
Stage: 10 Draft (Radar Editor, Access Rights) -> 20 Approve (WH Chief; Correction) -> 23 Logistic Approval (SPV Logistik DI) -> 26 In Progress (SPV Logistik DI; MASUK stage ini = DO otomatis dibuat) -> 30 Done (Print) ; 99 Correction.
DO dibuat: Draft, Source Document = no DI, Request By, Job = WOR, PIC Customer = receiver, Ship To = address, salin detail lines. Pesan "Delivery document with no X has been created" / "already exists".
Print DI (PDF "Delivery Instruction - <customer> - <no>"): DELIVERY INSTRUCTION, No, Date, Requested Delivery Date, Requestor, Destination Place, Goods Name, PO/SPK/LOI No, No. Jobs, Receiver, WA/Phone, PIC Email, Note; checklist DHO (Others: Document Name); Need Taka Logistic + Purpose + GR (Trading); tabel Code/Description/Qty/UoM; tanda tangan Requestor (Sales) & Received by Logistic Supervisor (e-sign Approve).

## Goods Receipt (Trading) vit_di_goods_receipt
Category = kategori WOR; Trading jika nama "Trading". Goods Receipt (tags) hanya tampil untuk Trading, editable Draft. Pilihan: Receipt gudang (bukan cancel) dari project WOR atau PO dengan analytic WOR; yang sudah dipakai DI lain dikecualikan. Error "Goods Receipt X is already used on another Delivery Instruction." Lines terisi otomatis dari GR (hanya Code yang bisa diketik; Import Lines disembunyikan).

## DO (vit.shipping_delivery) nomor 0003/DO/1126
Header readonly: Nomor, Date, Request By, Department, Expected Arrival, Job, Work Type, Source Document, DI, PI, PIC Customer, PO Customer, Customer, Ship To, Description. Tab Detail (editable Draft) & Note.
State: Draft --Approve ("Are you sure to Approve this Delivery ?")--> SPV Logistik --Approve--> Done ; Correction (wizard Remarks) dari Draft/SPV -> Correction --Reset to Draft--> Draft. Import/Export Lines di Draft.
Print "Download" (PDF Delivery Order): Number, Ship To, Address, Contact, PO No, Date, Phone, Email, Job No; tabel No, P/N, Product Name, Qty, Unit, Description; Note; kotak tanda tangan Inspected By, Approved For Shipment, Received By; FMP-07/08.

## Document Hand Over master: PO, LOI, SPMK, Others (warna), read-only di UI.

## E-sign: tiap Confirm PI/DI membuat vit.esign.signature (stage yang ditinggalkan, user, employee, tanggal, gambar tanda tangan dari HR Employee > Signature).

## Grup
- PI User (read) / PI Manager (full); PI Shipping; PI SPV Logistik
- DI User/Manager; DI Shipping; DI SPV Logistik (DB: read/write vit.pi & vit.di)
- Sales Radar Editor (Confirm Draft; record rule: hanya DI miliknya sebagai Requestor); Sales Radar Viewer (read PI/DI)
- Inventory WH Chief (Approve, Correction; DO rw); Inventory Logistic (DO full)

## Konfigurasi Sales (lihat juga menu)
Contracts (Contract Stage, Type Contract); Termin (invoice plan); UoM (Rotation RPM, Power HP/MW); Scope Of Works (Material: density, price/kg; Type Material: formula; SOW Stage; Template Sales: Equipment/Overhead/Summary SF); Production Cost (PC Stage, Customs Clearance Rate); Delivery and Pickup; Analysis (Price/Technical Analysis, Stage Radar Analysis); Bond Stage; Stage Customer Survey; WOR (WOR Request Stage, WOR Notification, WOR Page Configuration).
Radar Master Data: Agent, Category Radar, Customer (Is Customer), Equipment (wajib Tag Number, Year, Model Type, Rotation, Power, Customer, Category, Manufacturer; duplikat: 'Equipment with name "X" already exists.'), Industries, Manufacturer, Method Radar, Priority (ST 0%, XT 20%, XXT 40%), Segments, Type Document Attach. Radar Configuration: Agent Status, Area, BAPP, Category Activity, Equipment Category, Radar Stage, SPH, Type Radar; SF Stage.

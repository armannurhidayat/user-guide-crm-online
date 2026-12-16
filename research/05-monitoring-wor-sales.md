# Riset: Monitoring WOR per Bulan per Sales (path relatif addons/taka)

## Menu & action
- My Dashboard > Dashboard WOR (menu id 1429) -> ir.actions.client `vit_radar_dashboard.action_vit_sales_dashboard` (tag `vit_radar_dashboard.SalesDashboard`, judul "Dashboard WOR(Sales)"). Menu tanpa grup.
- Sales > Reporting > WOR By Salesman -> `vit_sales_wor_by_salesman.action_cetak_wor_by_salesman_wiz` (wizard `vit.cetak_wor_by_salesman_wizard`). Parent Sales > Reporting bergrup Sales / Administrator.

## Dashboard WOR (vit_radar_dashboard)
- Backend: `models/sale_order.py` (get_wor_summary_by_sales, get_wor_summary_by_month, get_wor_summary_sales_vs_month), `models/account_move.py` (get_revenue_invoice). Frontend: `static/src/js/sales_dashboard.js`, `static/src/xml/dashboard_sales.xml`, warna heatmap di `static/src/css/radar_dashboard.css`.
- Cakupan (`_get_domain_sql`): grup DSM (`vit_sales_sf_inherit.group_sales_sf_dsm`), Presdir (`group_sales_sf_presdir`), F&A (`vit_sales_radar_pc_inherit.group_sales_radar_pc_fa`), T&E (`group_sales_radar_pc_te`) = semua; SF Manager (`vit_sales_sf.group_sales_sf_module_manager`) = `u.department_id IN user.department_ids`; Radar Editor (`vit_sales_radar_2_inherit.group_sales_radar_editor`) = `worr_sales_id = user`; lainnya kosong.
- Filter default `year` (JS state). Periode: day/week/month/year/custom; `create_date BETWEEN date_from AND date_to` dengan date_to bertipe date (00:00) -> hari terakhir tidak terhitung, Day selalu kosong.
- Tabel 1-3 basis `sale_order.create_date`; kolom status: sent=Not Start, sale=In Progress, done=Finished, complete=Completed, hold, closed; Total = COUNT(*) (termasuk draft/warranty). Exclude cancel ditulis `'Cancel'` (tidak cocok dengan `cancel`). Value = SUM(amount_total).
- Label baris: GROUPING() -> Grand Total; WOR tanpa Sales -> No Sales.
- Heatmap: 0 abu (#787879), 1-4 #866aa5, 5-14 #684f8e, 15-29 #4a306f, >=30 #3a225c.
- Drill-down: openSummarySalesMonth (sales + create_date bulan, tahun berjalan atau tahun date_from Custom); openSalesData/openSalesStatus tanpa filter periode; openSalesTotal pakai tanggal hanya bila Custom; openMonthly* pakai period_date_from/to.
- Revenue Invoice: out_invoice, state draft/posted, payment_state paid/not_paid (partial/in_payment tidak ikut), JOIN sale_order on invoice_origin = so.name, JOIN users/partner (WOR tanpa Sales tidak ikut), basis invoice_date. Klik nilai -> list account.move by ids.

## WOR By Salesman (vit_sales_wor_by_salesman/wizard/cetak_wor_by_salesman.py)
- Period: selection tahun berjalan -5 s/d +4, default tahun berjalan.
- Sales = DISTINCT worr_sales_id dengan YEAR(date_order) = period. Nilai per bulan = SUM(sale_order_line.price_unit) untuk WOR sales tsb dengan MONTH/YEAR(date_order). Tidak ada filter state (cancel ikut) dan tidak ada filter peran.
- Template `static/report_openpyxl_wor_by_salesman.xlsx`: A1 "REPORT WOR", A2 "PERIODE <tahun>", header baris 5-6 (No, SALES, INITIAL, AKTUAL Januari-Desember, TOTAL), data mulai baris 7, baris TOTAL, "Dicetak Oleh", "Tanggal Cetak". INITIAL dari employee.initial.
- Nama file: `WOR BY SALESMAN - PERIODE <tahun>_<HHMMSS>.xlsx`. Bila tidak ada sales, file tidak dibuat.

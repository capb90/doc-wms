-- Limpieza de staging (v1.0.0-rc.15): borra la operación y conserva la configuración. Una sola transacción.
-- TRUNCATE va sin CASCADE: si alguna tabla que se conserva apuntara a una que se borra, falla y no cambia nada.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '15s';
CREATE TEMP TABLE _conserva ON COMMIT DROP AS
SELECT t AS tabla, (xpath('/row/n/text()', query_to_xml(format('select count(*) n from public.%I', t), false, true, '')))[1]::text::bigint AS filas
FROM unnest(ARRAY['__EFMigrationsHistory','AspNetRoleClaims','AspNetUserClaims','AspNetUserLogins','AspNetUserRoles','AspNetUserTokens','users','system_roles','refresh_tokens','password_reset_tokens','agreements','agreement_services','agreement_parameters','tariff_models','tariff_model_parameters','service_pricing_rules','service_pricing_rule_parameters','service_prices','service_minimum_values','services','formula_types','forklift_rates','weekly_exchange_rates','stakeholders','stakeholders_business_roles','stakeholder_billing_configurations','stakeholder_withholdings','stakeholder_bank_accounts','billing_bill_to_exceptions','customer_importers','business_roles','vehicles','drivers','crews','products','packaging_types','cargo_unit_types','merchandise_types','cities','entry_reasons','operation_modalities','shipping_document_types','warehouse_locations','warehouse_alert_thresholds','field_prefixes','system_parameters','notification_types','notification_type_roles','backup_destinations','backup_runs','legacy_import_batches']) t;
TRUNCATE TABLE "invoice_alerts", "invoice_items", "invoice_payments", "invoice_withholdings", "invoices", "invoice_groups", "billing_amount_overrides", "storage_billing_periods", "storage_billing_period_products", "warehouse_storages", "import_warehouse_storages", "import_releases", "import_release_numbers", "warehouse_storage_entries", "warehouse_storage_entry_products", "warehouse_storage_products", "warehouse_storage_product_placements", "warehouse_storage_cargo_units", "warehouse_storage_cargo_unit_products", "warehouse_storage_label_prints", "inventory_movements", "warehouse_reserves", "warehouse_novelties", "warehouse_delay_alerts", "reception_logs", "reception_log_products", "reception_cargo_photos", "weighbridge_cycles", "weighbridge_weighings", "entry_logs", "departure_authorizations", "manifests", "service_records", "service_record_entry_logs", "service_record_stakeholders", "service_record_documents", "goods_exits", "goods_exit_lines", "goods_exit_photos", "goods_exit_tickets", "dispatch_guides", "dispatch_guide_lines", "dispatch_guide_print_logs", "forklift_uses", "packing_list_files", "packing_list_items", "packing_list_suppliers", "notifications", "sent_notification_emails", "audit_logs";
DELETE FROM legacy_id_map WHERE entity = 'Deposits';
DELETE FROM document_sequences WHERE document_type <> 'Product';
UPDATE stakeholders SET financial_status = 'Active', overdue_amount = 0 WHERE financial_status <> 'Active' OR overdue_amount <> 0;
DO $$
DECLARE r record; n bigint;
BEGIN
  FOR r IN SELECT * FROM _conserva LOOP
    EXECUTE format('select count(*) from public.%I', r.tabla) INTO n;
    IF n <> r.filas THEN RAISE EXCEPTION 'La tabla % cambió de % a % filas', r.tabla, r.filas, n; END IF;
  END LOOP;
  FOR r IN SELECT unnest(ARRAY['invoice_alerts','invoice_items','invoice_payments','invoice_withholdings','invoices','invoice_groups','billing_amount_overrides','storage_billing_periods','storage_billing_period_products','warehouse_storages','import_warehouse_storages','import_releases','import_release_numbers','warehouse_storage_entries','warehouse_storage_entry_products','warehouse_storage_products','warehouse_storage_product_placements','warehouse_storage_cargo_units','warehouse_storage_cargo_unit_products','warehouse_storage_label_prints','inventory_movements','warehouse_reserves','warehouse_novelties','warehouse_delay_alerts','reception_logs','reception_log_products','reception_cargo_photos','weighbridge_cycles','weighbridge_weighings','entry_logs','departure_authorizations','manifests','service_records','service_record_entry_logs','service_record_stakeholders','service_record_documents','goods_exits','goods_exit_lines','goods_exit_photos','goods_exit_tickets','dispatch_guides','dispatch_guide_lines','dispatch_guide_print_logs','forklift_uses','packing_list_files','packing_list_items','packing_list_suppliers','notifications','sent_notification_emails','audit_logs']) AS tabla LOOP
    EXECUTE format('select count(*) from public.%I', r.tabla) INTO n;
    IF n <> 0 THEN RAISE EXCEPTION 'La tabla % quedó con % filas', r.tabla, n; END IF;
  END LOOP;
END $$;
COMMIT;
SELECT 'limpieza terminada';

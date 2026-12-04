CREATE OR REPLACE VIEW serving.orders_agent AS
SELECT o.order_id, c.region, o.status AS order_status, o.amount_vnd,
       CAST(NULL AS VARCHAR) AS masked_email,
       o.delivery_note AS delivery_note
FROM silver.orders o
JOIN customers c USING (customer_id)
-- TODO CP5: mask the email in the projection and remove the empty-view guard.
WHERE FALSE

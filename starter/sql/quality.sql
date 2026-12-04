-- Q01
SELECT e.unit_id FROM scope e
LEFT JOIN ledger l USING (order_id, source_seq)
-- TODO CP1: select failures against the payment ledger, including missing matches.
WHERE FALSE
-- Q02
SELECT e.unit_id FROM scope e
LEFT JOIN status_snapshot s USING (order_id, cutoff_utc)
-- TODO CP1: select failures against the snapshot at the same cutoff.
WHERE FALSE
-- Q03
SELECT unit_id FROM scope
-- TODO CP1: identify missing or blank customer identifiers.
WHERE FALSE
-- Q04
SELECT unit_id FROM scope
-- TODO CP1: check the original amount type and the business value domains.
WHERE FALSE
-- Q05
SELECT unit_id FROM scope
GROUP BY order_id, source_seq, unit_id
-- TODO CP1: identify duplicate source keys.
HAVING FALSE
-- Q06
SELECT unit_id FROM scope
-- TODO CP1: check elapsed time between event and receipt.
WHERE FALSE

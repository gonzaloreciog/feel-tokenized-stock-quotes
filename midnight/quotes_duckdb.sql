CREATE TEMP TABLE wide AS
SELECT start_date_ny, ticker, order_usd, contract_slot,
       noon_bp, next_hour_bp, midnight_bp, next_noon_bp
FROM read_csv('feel-noon-midnight-stock-quotes-2026-12.csv', types = {
    'start_date_ny': 'VARCHAR',
    'noon_bp': 'DECIMAL(22,8)',
    'next_hour_bp': 'DECIMAL(22,8)',
    'midnight_bp': 'DECIMAL(22,8)',
    'next_noon_bp': 'DECIMAL(22,8)'
});

CREATE TEMP VIEW priced AS
UNPIVOT wide
ON noon_bp, next_hour_bp, midnight_bp, next_noon_bp
INTO NAME hour VALUE gap_bp;

SELECT count(*) AS cells,
       count(DISTINCT (start_date_ny, ticker, order_usd, contract_slot)) AS keys_left
FROM priced;

CREATE TEMP VIEW grid AS
SELECT * FROM wide
UNPIVOT INCLUDE NULLS (
    gap_bp FOR hour IN (noon_bp, next_hour_bp, midnight_bp, next_noon_bp)
);

SELECT order_usd,
       count(*) AS cells,
       count(gap_bp) AS priced,
       count(*) - count(gap_bp) AS missing,
       count(*) FILTER (WHERE gap_bp = 0) AS at_low
FROM grid
GROUP BY order_usd
ORDER BY order_usd;

INSERT INTO backend_daily_lowest_price (product_id, brand_id, shop_id, price, full_name, timestamp)
SELECT DISTINCT ON (p.chip) p.chip, pr.brand_id, pr.shop_id, pr.price, pr.full_name, pr.timestamp
FROM backend_product AS p
JOIN (
    SELECT product_id, MIN(price) AS price
    FROM backend_price
    WHERE timestamp = '{param1}'
    GROUP BY product_id
) AS min_price
ON p.chip = min_price.product_id
JOIN backend_price AS pr
ON pr.product_id = p.chip AND pr.price = min_price.price
WHERE timestamp = '{param1}'
ORDER by chip asc
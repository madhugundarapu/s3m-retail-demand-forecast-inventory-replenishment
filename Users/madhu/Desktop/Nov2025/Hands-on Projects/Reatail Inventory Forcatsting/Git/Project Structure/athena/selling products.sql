SELECT product_id, SUM(total_quantity) AS units_sold
FROM s3m_daily_product_demand
GROUP BY product_id
ORDER BY units_sold DESC
LIMIT 5;
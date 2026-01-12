SELECT date, SUM(total_quantity) AS total_units
FROM s3m_daily_product_demand
GROUP BY date
ORDER BY date;
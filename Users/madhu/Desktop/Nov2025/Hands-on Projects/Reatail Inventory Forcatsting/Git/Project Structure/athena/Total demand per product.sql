SELECT
  product_id,
  SUM(total_quantity) AS total_demand
FROM s3m_daily_product_demand
GROUP BY product_id
ORDER BY total_demand DESC;
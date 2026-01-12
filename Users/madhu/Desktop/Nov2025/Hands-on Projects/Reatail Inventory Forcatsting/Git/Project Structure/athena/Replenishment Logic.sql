SELECT
  product_id,
  SUM(total_quantity) AS monthly_demand,
  CASE
    WHEN SUM(total_quantity) > 100 THEN 'REPLENISH'
    ELSE 'OK'
  END AS replenishment_status
FROM s3m_retail_db.s3m_daily_product_demand
GROUP BY product_id;
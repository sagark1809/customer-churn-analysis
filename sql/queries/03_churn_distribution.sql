--  03 CHURN DISTRIBUTION
SELECT 
    churn,
    COUNT(*) AS customer_count
FROM customer_churn
GROUP BY churn;
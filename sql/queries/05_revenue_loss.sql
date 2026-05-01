--  05 REVENUE LOST
SELECT 
    ROUND(SUM(monthlycharges), 2) AS revenue_lost
FROM customer_churn
WHERE churn = 1;
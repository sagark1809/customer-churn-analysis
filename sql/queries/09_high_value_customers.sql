-- 09 HIGH VALUE CUSTOMERS CHURNING
SELECT 
    churn,
    ROUND(AVG(monthlycharges), 2) AS avg_monthly,
    ROUND(SUM(monthlycharges), 2) AS total_revenue
FROM customer_churn
GROUP BY churn;
-- 06 AVERAGE MONTHLY CHARGES
SELECT 
    churn,
    ROUND(AVG(monthlycharges), 2) AS avg_monthly_charge
FROM customer_churn
GROUP BY churn;
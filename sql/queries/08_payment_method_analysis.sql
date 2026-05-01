-- 08 PAYMENT METHOD VS CHURN
SELECT 
    paymentmethod,
    COUNT(*) AS total_customers,
    ROUND(AVG(churn), 3) AS churn_rate
FROM customer_churn
GROUP BY paymentmethod
ORDER BY churn_rate DESC;
--  04 CHURN BY CONTRACT
SELECT 
    contract,
    COUNT(*) AS total_customers,
    ROUND(AVG(churn), 3) AS churn_rate
FROM customer_churn
GROUP BY contract
ORDER BY churn_rate DESC;
--  02 CHURN RATE
SELECT 
    ROUND(AVG(churn), 3) AS churn_rate
FROM customer_churn;
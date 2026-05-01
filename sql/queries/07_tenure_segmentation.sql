-- 07 TENURE SEGMENTATION
SELECT 
    CASE 
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '48+ Months'
    END AS tenure_group,

    COUNT(*) AS total_customers,
    ROUND(AVG(churn), 3) AS churn_rate

FROM customer_churn
GROUP BY tenure_group
ORDER BY churn_rate DESC;
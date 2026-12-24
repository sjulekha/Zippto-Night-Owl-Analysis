USE zippto_night_owl;

TRUNCATE TABLE cleaned_orders;

LOAD DATA LOCAL INFILE
'C:/Users/szule/Downloads/Zippto-Night-Owl-Analysis/data/Cleaned/cleaned_orders_mysql.csv'
INTO TABLE cleaned_orders
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

SELECT COUNT(*) AS total_records
FROM cleaned_orders;

USE zippto_night_owl;

SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT order_id) AS unique_orders,
    SUM(gmv) AS total_gmv,
    SUM(net_revenue) AS total_revenue
FROM cleaned_orders;

### City-wise Revenue Analysis
SELECT
    city_clean,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(gmv), 2) AS total_gmv,
    ROUND(SUM(net_gmv), 2) AS total_net_gmv,
    ROUND(SUM(net_revenue), 2) AS total_revenue
FROM cleaned_orders
GROUP BY city_clean
ORDER BY total_revenue DESC;

### Night vs Non-Night Analysis

SELECT
    CASE
        WHEN is_night = 1 THEN 'Night'
        ELSE 'Non-Night'
    END AS order_period,
    COUNT(*) AS total_orders,
    ROUND(SUM(net_revenue), 2) AS total_revenue,
    ROUND(AVG(delivered_minutes), 2) AS avg_delivery_time
FROM cleaned_orders
GROUP BY is_night
ORDER BY is_night DESC;

### Business insights
#. Night orders represent approximately 9.26% of total orders.
#. Night delivery takes 3.39 minutes longer on average.
#. Non-night operations generate substantially more revenue.

### Hourly Night Demand Analysis
SELECT
    order_hour,
    COUNT(*) AS total_orders,
    ROUND(SUM(net_revenue), 2) AS total_revenue,
    ROUND(AVG(delivered_minutes), 2) AS avg_delivery_time
FROM cleaned_orders
WHERE is_night = 1
GROUP BY order_hour
ORDER BY order_hour;

# Business insight
# Midnight generates the highest demand, accounting for approximately 41.9% of night orders. Demand declines consistently after midnight.

### City-wise Night Order Analysis
SELECT
    city_clean,
    COUNT(*) AS night_orders,
    ROUND(SUM(net_revenue), 2) AS night_revenue,
    ROUND(AVG(delivered_minutes), 2) AS avg_delivery_time
FROM cleaned_orders
WHERE is_night = 1
GROUP BY city_clean
ORDER BY night_revenue DESC;

#Business insight:
# Bengaluru generates the highest night revenue, followed by Mumbai. Delivery times are similar across all four cities.

#Night Profitability Analysis
SELECT
    city_clean,
    COUNT(*) AS night_orders,

    ROUND(SUM(net_revenue), 2) AS night_revenue,

    ROUND(SUM(
        CASE
            WHEN order_hour BETWEEN 0 AND 3 THEN 58
            ELSE 42
        END
    ), 2) AS rider_cost,

    ROUND(COUNT(*) * 7, 2) AS packaging_cost,

    515200 AS store_cost,

    ROUND(
        SUM(
            CASE
                WHEN order_hour BETWEEN 0 AND 3 THEN 58
                ELSE 42
            END
        ) + COUNT(*) * 7 + 515200,
        2
    ) AS total_cost,

    ROUND(
        SUM(net_revenue) -
        (
            SUM(
                CASE
                    WHEN order_hour BETWEEN 0 AND 3 THEN 58
                    ELSE 42
                END
            ) + COUNT(*) * 7 + 515200
        ),
        2
    ) AS contribution

FROM cleaned_orders
WHERE is_night = 1
GROUP BY city_clean
ORDER BY contribution DESC;

#1. Bengaluru is performing best, with the smallest loss.
#2. Mumbai is the second-best performing city.
#3. Hyderabad and Gurugram have significantly higher losses.
#4. All four cities are currently operating at a negative contribution.

#Overall night profitability 
SELECT
    COUNT(*) AS total_night_orders,
    ROUND(SUM(net_revenue), 2) AS total_night_revenue,
    ROUND(COUNT(*) * 58, 2) AS rider_cost,
    ROUND(COUNT(*) * 7, 2) AS packaging_cost,
    2060800 AS store_cost,
    ROUND(
        COUNT(*) * 58 +
        COUNT(*) * 7 +
        2060800, 2
    ) AS total_operating_cost,
    ROUND(
        SUM(net_revenue) -
        (COUNT(*) * 58 + COUNT(*) * 7 + 2060800), 2
    ) AS contribution
FROM cleaned_orders
WHERE is_night = 1;

#- Revenue is lower than total operating cost.
#- Rider and store costs are the major expenses.
#- The business needs more orders, better revenue per order, lower costs, or a combination of these to reach break-even.

#Calculate break-even orders
SELECT
    29343 AS current_orders,
    3968095 AS total_operating_cost,
    ROUND(3336584.41 / 29343, 2) AS revenue_per_order,
    ROUND(3968095 / 29343, 2) AS cost_per_order,
    ROUND(
        3968095 / (3336584.41 / 29343),
        0
    ) AS break_even_orders,
    ROUND(
        (3968095 / (3336584.41 / 29343)) - 29343,
        0
    ) AS additional_orders_required;
    
#Calculate the break-even gap percentage
SELECT
    ROUND(
        (5554 / 29343) * 100,
        2
    ) AS additional_orders_percentage;
#Final night profitability findings
#- Current night orders: 29,343
#- Break-even orders: 34,897
#- Additional orders required: 5,554
#- Additional order growth required: 18.93%
#- Current contribution: −₹6,31,510.59

# One important distinction: This 18.93% is based on the simplified break-even estimate. 
#Since each additional order also brings rider and packaging costs, a more realistic break-even calculation should account for those variable costs.
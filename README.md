# Zippto Night Owl – Business Performance & Profitability Analysis

## Project Notebook

[View Complete Jupyter Notebook](notebooks/Zippto_Night_Owl_Business_Analysis.ipynb)

## Project Overview

Zippto is a quick-commerce business operating across four Indian cities: Bengaluru, Mumbai, Gurugram, and Hyderabad.

This project analyses Zippto's **Night Owl initiative**, introduced to support late-night orders between **12:00 AM and 3:59 AM IST**.

The objective is to evaluate the business performance of late-night operations, understand city-wise profitability, identify operational cost drivers, analyse customer ordering behaviour, and measure the impact of a free-delivery experiment.

The analysis uses Python and statistical methods to translate raw business data into actionable insights and recommendations.

## Business Objectives

- Evaluate overall business and late-night performance.
- Compare order volume and revenue across four cities.
- Analyse the cost structure and contribution of Night Owl operations.
- Identify the most and least efficient cities.
- Understand hourly late-night demand patterns.
- Evaluate whether free delivery improves customer ordering frequency, revenue, and conversion.

## Dataset Description

The project uses the following datasets:

| Dataset | Description |
|---|---|
| orders.csv | Order-level transaction data |
| customers.csv | Customer information |
| stores.csv | Store details and night-enabled status |
| riders.csv | Rider information |
| cost_rider_by_hour.csv | Hourly rider cost information |
| cost_sheet.json | Business revenue and operating cost assumptions |
| experiment_assignment.csv | Customer allocation for the A/B experiment |

**Analysis period:** 28 September 2026 – 22 November 2026 for Night Owl operations.

**Cities covered:** Bengaluru, Mumbai, Gurugram, and Hyderabad.

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook
- Statistical Hypothesis Testing
- Exploratory Data Analysis (EDA)

## Data Cleaning & Preparation

The raw order dataset contained duplicate records, test orders, refund transactions, inconsistent city values, and timestamps requiring timezone standardisation.

The following steps were performed:

- Removed duplicate order IDs.
- Standardised city names.
- Identified and separated refund transactions.
- Identified test orders.
- Converted UTC timestamps into Indian Standard Time (IST).
- Filtered delivered, non-test orders for the main analysis.
- Created additional analytical columns, including order hour, night-order flag, net GMV, and net revenue.

**Final cleaned dataset:** 316,981 delivered, non-test orders.

## Key Business Findings

### 1. Overall Business Performance

- Total delivered orders: 316,981
- Total GMV: ₹17.96 crore
- Total net revenue: ₹4.34 crore
- Average net GMV per order: ₹556.05
- Average delivery time: 9.44 minutes

### 2. Night Owl Performance

- Night orders: 29,343
- Night orders represented approximately 9.26% of total orders.
- Night revenue: ₹33.37 lakh
- Night revenue represented approximately 7.70% of total revenue.
- Average night delivery time: 12.51 minutes.

### 3. Night Owl Contribution Analysis

The analysis considered store operating costs, rider costs, and packaging costs.

| Metric | Result |
|---|---:|
| Night revenue | ₹33,36,581.57 |
| Store operating cost | ₹20,60,800 |
| Rider cost | ₹17,01,894 |
| Packaging cost | ₹2,05,401 |
| Total modeled operating cost | ₹39,68,095 |
| Contribution after modeled costs | -₹6,31,513.43 |
| Contribution margin | -18.93% |

The Night Owl initiative generated a negative contribution after the modeled operating costs during the analysis period.

### 4. City-wise Performance

Bengaluru demonstrated the strongest night-time unit economics, followed by Mumbai.

Gurugram and Hyderabad recorded higher costs per order relative to their revenue per order, resulting in larger negative contributions.

| City | Contribution per Order |
|---|---:|
| Bengaluru | -₹1.77 |
| Mumbai | -₹9.41 |
| Gurugram | -₹50.65 |
| Hyderabad | -₹52.14 |

### 5. Hourly Demand Analysis

Late-night demand was highest at midnight and declined progressively through the early morning.

- 12 AM recorded 12,281 orders.
- 1 AM recorded 8,796 orders.
- 2 AM recorded 5,303 orders.
- 3 AM recorded 2,963 orders.

This suggests an opportunity to review rider allocation and operational coverage based on hourly demand.

### 6. A/B Testing – Free Delivery Experiment

A customer-level A/B test compared a control group with a free-delivery treatment group.

| Metric | Control | Free Delivery |
|---|---:|---:|
| Customers | 20,902 | 21,098 |
| Average orders per customer | 4.07 | 4.20 |
| Average revenue per customer | ₹557.14 | ₹557.32 |
| Conversion rate | 89.46% | 89.50% |

**Statistical findings:**

- Average orders per customer increased by approximately 3.17%.
- The difference in order frequency was statistically significant (p = 0.000115).
- Revenue per customer did not show a statistically significant difference (p = 0.969).
- Conversion rate did not show a statistically significant difference (p = 0.891).

The results indicate higher ordering frequency in the free-delivery group, but further evaluation of delivery-fee economics and incremental contribution is required before recommending a full rollout.

## Business Recommendations

1. Review the Night Owl operating model in Gurugram and Hyderabad, where contribution per order is lowest.
2. Prioritise demand-based rider scheduling, particularly after 1 AM.
3. Evaluate store utilisation and fixed operating costs across night-enabled locations.
4. Investigate whether the free-delivery experiment's increase in order frequency can offset the associated delivery-fee reduction.
5. Continue monitoring contribution per order, order frequency, revenue, and conversion before scaling the initiative.

## Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- Business and Revenue Analysis
- Cost and Contribution Analysis
- City-wise Performance Analysis
- Customer Behaviour Analysis
- A/B Testing
- Statistical Hypothesis Testing
- Business Insight Generation
- Data-driven Recommendations


## Business Visualisations

### 1. City-wise Net Revenue
![City-wise Net Revenue](visuals/city_wise_revenue.png)

### 2. Night vs Non-Night Revenue
![Night vs Non-Night Revenue](visuals/night_vs_day.png)

### 3. Hourly Night Order Demand
![Hourly Night Order Demand](visuals/hourly_night_demand.png)

### 4. City-wise Night Owl Contribution
![City-wise Night Owl Contribution](visuals/city_contribution.png)

### 5. Free Delivery A/B Test
![Free Delivery A/B Test](visuals/ab_test_comparison.png)

## Conclusion

The analysis highlights that:

- Bengaluru demonstrates the strongest Night Owl contribution performance.
- Midnight is the highest-demand period for late-night orders.
- Night operations currently generate a negative contribution after the modeled operating costs.
- Free delivery increased average ordering frequency, although revenue improvement was not statistically significant.

The findings suggest opportunities to optimise rider allocation, review city-level operating costs, and evaluate promotional strategies based on incremental contribution.


---

## SQL Analysis (MySQL)

SQL was used to analyse business performance, late-night demand and operational profitability.

### Key SQL Analysis

- Data validation and record verification.
- City-wise revenue and order analysis.
- Night vs non-night performance comparison.
- Hourly night demand analysis.
- City-wise night profitability.
- Overall night operating cost and contribution analysis.
- Break-even order estimation.

### SQL Skills Used

- Aggregate functions: SUM(), COUNT(), AVG()
- GROUP BY and ORDER BY
- CASE statements
- WHERE clause and conditional filtering
- Mathematical calculations and ROUND()

**SQL Script:** [View SQL Business Analysis](SQL/night_owl_business_analysis.sql)


## Author

**Julekha Shaikh**

Data Analytics | Python | SQL | Business Analysis

[GitHub Profile](https://github.com/sjulekha)

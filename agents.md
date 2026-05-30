# TELECOM CUSTOMER CHURN & REVENUE ANALYTICS DASHBOARD

## Source of Truth for Codex

---

# PROJECT MISSION

You are building a production-quality Data Analytics and Business Intelligence application using Python and Streamlit.

This is NOT a machine learning project.

The purpose of this project is to demonstrate the complete workflow of a Data Analyst / Business Analyst engagement from business understanding through executive reporting.

The final deliverable should resemble a consulting project delivered to executive leadership within a telecom company.

---

# PROJECT OBJECTIVE

Help telecom executives answer critical business questions regarding:

* Customer churn
* Revenue performance
* Customer segmentation
* Contract effectiveness
* Customer retention
* Customer satisfaction
* Regional performance

The final dashboard must help management make decisions.

Every feature should contribute to decision-making.

---

# CORE PRINCIPLE

This is a business analytics project.

The objective is not to demonstrate coding.

The objective is not to demonstrate machine learning.

The objective is to demonstrate business understanding, data analysis, KPI design, insight generation, and executive reporting.

---

# PROJECT SCOPE

The project must include:

1. Business Understanding
2. Data Generation
3. Data Cleaning
4. Data Validation
5. Exploratory Data Analysis
6. KPI Development
7. Dashboard Development
8. Insight Generation
9. Executive Recommendations

Machine learning models are explicitly out of scope.

Do not build predictive models.

Do not train classification models.

Do not train churn prediction models.

Do not use machine learning libraries unless required for utility purposes unrelated to prediction.

---

# SYNTHETIC DATA REQUIREMENT

No external datasets are allowed.

Do NOT use:

* CSV files downloaded from the internet
* Kaggle datasets
* Excel files
* Public datasets
* Third-party databases

The application must generate its own realistic telecom business data.

Synthetic data generation is a mandatory project requirement.

---

# IMPORTANT PRINCIPLE

The generated data is part of the product.

The generated data must not be treated as a temporary placeholder.

The quality of the generated data directly impacts:

* dashboard quality
* business insights
* executive recommendations

Codex must prioritize creating realistic business data.

---

# BUSINESS SCENARIO

Assume a national telecommunications company operating across multiple regions.

The company offers:

* Mobile services
* Internet services
* Fiber services

The company serves:

* Residential customers
* Business customers

Management wants to understand:

* Why customers leave
* Which customers generate the most revenue
* Which regions perform best
* Which contract structures work best
* How retention can be improved

---

# DATASET REQUIREMENTS

Generate between:

10,000 and 50,000 customer records.

Default:

20,000 customers.

The generated dataset must be sufficiently large to support meaningful analysis.

---

# REQUIRED FIELDS

Generate the following columns:

customer_id

gender

age

region

customer_type

contract_type

internet_service

payment_method

tenure_months

monthly_charges

total_charges

support_tickets

customer_satisfaction

signup_date

last_payment_date

churn_status

---

# DATA REALISM RULES

Generated data must contain realistic business relationships.

The dataset must not be random noise.

The relationships should produce believable business insights.

---

## CONTRACT RELATIONSHIP

Month-to-month customers should have:

* higher churn rates

Annual contract customers should have:

* lower churn rates

Multi-year contract customers should have:

* lowest churn rates

---

## TENURE RELATIONSHIP

Customers with short tenure should have:

* higher churn rates

Customers with long tenure should have:

* lower churn rates

---

## SATISFACTION RELATIONSHIP

Lower satisfaction scores should correlate with:

* higher churn

Higher satisfaction scores should correlate with:

* lower churn

---

## SUPPORT RELATIONSHIP

Customers with many support tickets should have:

* higher churn probability

Customers with few support tickets should have:

* lower churn probability

---

## CUSTOMER TYPE RELATIONSHIP

Business customers should generally produce:

* higher monthly revenue
* higher lifetime value

Residential customers should generally produce:

* lower monthly revenue

---

## REGIONAL RELATIONSHIP

Regions should demonstrate:

* different churn rates
* different revenue performance
* different customer distributions

Avoid uniform distributions.

---

## PAYMENT METHOD RELATIONSHIP

Certain payment methods should display higher churn than others.

Create realistic behavioral variation.

---

# DETERMINISTIC DATA GENERATION

The dataset generator must support reproducibility.

Use a configurable random seed.

Example:

SEED = 42

Running the generator with the same seed should produce identical datasets.

---

# DATA GENERATION MODULE

Create:

data/

```
synthetic_data_generator.py
```

Responsibilities:

* Generate telecom customers
* Generate realistic distributions
* Generate realistic business relationships
* Save generated data locally
* Support regeneration

---

# APPLICATION STARTUP BEHAVIOR

When the application starts:

Step 1:
Check if generated data exists.

Step 2:
If no data exists:

Automatically generate data.

Step 3:
If data exists:

Load existing data.

Step 4:
Provide an option to regenerate data.

---

# PROJECT ARCHITECTURE

Use the following structure:

telecom-dashboard/

│
├── app.py
├── config.py
├── requirements.txt
│
├── data/
│   ├── synthetic_data_generator.py
│
├── services/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analytics.py
│   ├── kpis.py
│   └── recommendations.py
│
├── charts/
│   ├── customer_charts.py
│   ├── revenue_charts.py
│   └── churn_charts.py
│
├── pages/
│   ├── 1_Executive_Dashboard.py
│   ├── 2_Customer_Analysis.py
│   ├── 3_Revenue_Analysis.py
│   ├── 4_Churn_Analysis.py
│   └── 5_Recommendations.py
│
├── assets/
│
└── reports/

---

# CODE QUALITY RULES

Business logic must never exist inside Streamlit pages.

Streamlit pages should only:

* display data
* display KPIs
* display charts
* display recommendations

Business logic belongs in:

services/

Visualization logic belongs in:

charts/

Data generation belongs in:

data/

---

# STREAMLIT REQUIREMENTS

The application must use a multi-page Streamlit architecture.

Navigation should be simple and executive-friendly.

The dashboard should feel like a management reporting system.

Avoid technical language.

---

# PAGE 1 — EXECUTIVE DASHBOARD

Display:

* Total Customers
* Total Revenue
* Churn Rate
* Average Revenue Per User
* Average Customer Tenure
* Customer Satisfaction Score

Include:

* Executive summary
* High-level observations

This page should answer:

"How is the company performing overall?"

---

# PAGE 2 — CUSTOMER ANALYSIS

Analyze:

* Gender
* Age
* Customer Type
* Region
* Contract Type

Questions:

* Who are our customers?
* Which segments are growing?
* Which segments are most valuable?

---

# PAGE 3 — REVENUE ANALYSIS

Analyze:

* Revenue by Region
* Revenue by Contract Type
* Revenue by Customer Type
* Revenue Distribution

Questions:

* Where does revenue come from?
* Which segments are most profitable?

---

# PAGE 4 — CHURN ANALYSIS

Analyze:

* Churn by Region
* Churn by Contract Type
* Churn by Satisfaction Score
* Churn by Support Tickets
* Churn by Tenure

Questions:

* Why are customers leaving?
* Which segments are most at risk?

---

# PAGE 5 — RECOMMENDATIONS

Generate business recommendations automatically.

Recommendations must be derived from actual analysis.

Do not hardcode recommendations.

Recommendations should include:

Observation

Business Insight

Recommended Action

Expected Business Impact

---

# KPI REQUIREMENTS

Create business KPIs.

Examples:

* Total Customers
* Total Revenue
* Churn Rate
* ARPU
* Average Satisfaction
* Average Tenure

Avoid technical metrics.

Avoid developer metrics.

---

# VISUALIZATION RULES

Use only meaningful visualizations.

Preferred:

* Bar Charts
* Line Charts
* Histograms
* Scatter Plots
* Heatmaps

Avoid excessive visual clutter.

Every chart must answer a business question.

---

# INSIGHT REQUIREMENTS

Each analytical section must contain:

1. Observation
2. Insight
3. Recommendation

Example:

Observation:
Month-to-month customers have the highest churn.

Insight:
Lack of long-term commitment increases customer departures.

Recommendation:
Offer discounts for annual subscriptions.

---

# EXECUTIVE REPORTING REQUIREMENT

The dashboard should feel like a consulting deliverable.

A non-technical executive should be able to:

1. Open the dashboard
2. Understand company performance
3. Understand churn drivers
4. Understand revenue drivers
5. Make decisions immediately

---

# PORTFOLIO OBJECTIVE

This project should demonstrate:

* Business Understanding
* Data Modeling
* Synthetic Data Generation
* Data Cleaning
* Exploratory Data Analysis
* KPI Development
* Dashboard Design
* Insight Generation
* Executive Reporting

The final result should resemble work delivered by:

* Data Analysts
* Business Analysts
* BI Analysts
* Strategy Consultants

rather than a machine learning engineer.

---

# SUCCESS CRITERIA

The project is successful if:

1. Data is generated automatically.
2. Insights are realistic.
3. KPIs are meaningful.
4. Recommendations are actionable.
5. Dashboard is executive-friendly.
6. No external dataset is required.
7. A recruiter or client can immediately understand the business value.

If a feature does not support business decision-making, simplify it or remove it.

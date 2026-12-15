## --- Part A: Supabase Setup --- ##

# --- Step 5: Confirm --- #
Write a sentence confirming your project is set up (or note any issues you ran into).

I was able to find weather_raw and weather_enriched listed in "Table Editor" with no data just the column name at the top. 

# --- Part B: Cost Cost Analysis --- #
Scenario A — Lightweight compute: A t3.micro EC2 instance (1 vCPU, 1 GB RAM), on-demand pricing, running 8 hours per day, 5 days per week (approximately 160 hours per month). Use the US East (N. Virginia) region.
# 1 instances x 0.0104 USD On Demand hourly cost x 160 hours in a month  = 1.664000 USD
    On-Demand instances (monthly): 1.664000 USD

Scenario B — Heavy analytics workload: A p3.2xlarge EC2 instance (8 vCPU, 1 V100 GPU), running 24/7 for the full month (730 hours); an RDS db.m5.large instance (2 vCPU, 8 GB RAM); and an S3 Standard storage bucket with 1 TB of data. Use US East (N. Virginia).
# p3.2xlarge : 
    1 instances x 3.06 USD On Demand hourly cost x 730 hours in a month = 2233.800000 USD
    On-Demand instances (monthly): 2233.800000 USD
# db.m5.large: 
    1 instance(s) x 0.6 USD hourly x (100 / 100 Utilized/Month) x 730 hours in a month = 438.0000 USD (RDS Custom for SQL Server)
    RDS Custom instance(s) cost (monthly): 438.00 USD
    RDS Custom for SQL Server cost (upfront): 0.00 USD
# S3 standard storage: 
    3 Standard storage: 1 TB per month x 1024 GB in a TB = 1024 GB per month
    Pricing calculations
    Tiered price for: 1,024 GB
    1,024 GB x 0.023 USD = 23.55 USD
    Total tier cost = 23.552 USD (S3 Standard storage cost)
    S3 Standard cost (monthly): 23.55 USD

# 2,718.35 USD monthly cost. 


What each scenario costs, and whether the numbers surprised you.
# For scenario A, running instance approximately 160 hour per month in the US Est (N. Virginia) costs about $1.66 per month when using On Demand pricing. 

# For scenario B, the monthly cost is around $2,718.35 a month, when running p3.2xlarge GPU continuously for 730 hours per month which costs $2,233.80 per month. Plus another $438.00 per month with RDS dm.m5.large. Plus 1 TB of S3 Standard storage which costs $23.55 per month.  

I was suprised to see the huge cost difference between both scenarios. With scenario A costing less than $2 and with scenario B costing more than $2,700 per month. This really shows how expensive GPU-powered workloads are compared to basic compute resources. 

(Optional) Anything interesting you found while exploring the calculator beyond the two required scenarios — include this only if you chose to explore further.
A sentence on how the two scenarios compare — what does the cost difference tell you about when a GPU instance is or isn't worth it? 
# These scenarios tell me that GPU instance are only worth it when additional processing power is needed, for example for machine learning or large analytical workload. When it's not needed for example when making simpler applications something standard is more practical and more affordable. 


Video Link: 
https://youtu.be/wZmef3MqEsk 
{{ config(materialized='table') }}

select
    city,
    count(*) as total_customers,
    avg(age) as avg_age
from {{ ref('stg_customers') }}
group by city

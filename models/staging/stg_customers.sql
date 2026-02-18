 select
    id,
    name,
    age,
    city,
    case
        when age < 30 then 'young'
        when age between 30 and 40 then 'mid'
        else 'senior'
    end as age_group
from {{ ref('src_customers') }}

select 
distinct cast(to_char(month,'YYYYMM') as int) as date_id,
month,
cast (extract (quarter from month) as int) as quarter,
cast (extract (year from month) as int) as year
from {{ ref('stg_credit_monthly') }}

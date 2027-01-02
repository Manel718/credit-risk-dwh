select distinct client_id,age,sex,education,marriage
from {{ ref('stg_credit_monthly') }}

select client_id, month
from {{source('raw','credit_monthly')}}
limit 10




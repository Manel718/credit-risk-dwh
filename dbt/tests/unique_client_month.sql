select client_id,month,count(*)
from {{ ref('stg_credit_monthly') }}
group by month , client_id
having count(*)>1
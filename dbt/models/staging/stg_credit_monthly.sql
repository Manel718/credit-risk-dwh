
select sex, age,pay_status,
cast(client_id as int) as client_id,
cast(month as date) as month,
cast (credit_limit as Numeric) as credit_limit,
cast(bill_amount as Numeric) as bill_amount,
cast (payment_amount as Numeric) as payment_amount,
case when education in (0,5,6) then 4 
     else education end as education,
case when marriage = 0 then 3
     else marriage end as marriage,
case when pay_status in (-2,-1,0)  then 0 
     else pay_status end as delay_months

from {{source('raw','credit_monthly')}}



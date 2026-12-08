select 
v.customer_id,
count(v.customer_id) as count_no_trans  
from Visits v
left join Transactions t
using(visit_id)
where t.amount is null
group by v.customer_id

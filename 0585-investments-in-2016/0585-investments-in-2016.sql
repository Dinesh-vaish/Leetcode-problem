with cte as(
    select concat(lat,',',lon) as locations
    from Insurance
    group by lat,lon
    having count(pid)>1),
cte2 as(
    select 
        distinct i1.*
    from Insurance i1
    left join Insurance i2
    using(tiv_2015)
    where i1.pid<>i2.pid
    and concat(i1.lat,',',i1.lon) not in(select locations from cte))

select 
round(sum(tiv_2016),2) as tiv_2016
from cte2;


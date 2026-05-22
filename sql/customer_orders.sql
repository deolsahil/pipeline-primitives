create table mart.customer_orders as
select
  c.customer_id,
  c.country,
  count(o.order_id) as order_count
from raw.customers c
join raw.orders o on o.customer_id = c.customer_id
group by c.customer_id, c.country;


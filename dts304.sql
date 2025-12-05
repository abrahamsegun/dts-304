-- 1. 
CREATE Table cust_table (
    customer_name TEXT,
    purchase_date DATE,
    product_id TEXT,
    product_category TEXT,
    amount NUMERIC(10,2)

);
select * from cust_table;
-- I use import tool on pg to import the files from my machine


--- creating a primary index


-- 2. a
alter table cust_table
add column customer_id serial primary key;

-- seconary index on product_category

create index idx_pro_ctg
on cust_table (product_category);

-- crtate non-clustered index on purchase_date
CREATE INDEX idx_purchase_date
ON cust_table (purchase_date);

-- verifying the indexes 
-- List indexes on cust_table
-- List all indexes on a table
SELECT
    indexname,
    indexdef
FROM
    pg_indexes
WHERE
    tablename = 'cust_table';


-- write sql query to 
--  retrieve all purchases in a date range

select 
   customer_name,
   purchase_date,
   product_id
from cust_table
where purchase_date between '2025-01-03' AND '2025-01-06';

--  retrieve all purchases in a given category

select 
   customer_name,
   purchase_date,
   product_id,
   product_category
from cust_table
where product_category = 'Electronics';


-- 3. 


















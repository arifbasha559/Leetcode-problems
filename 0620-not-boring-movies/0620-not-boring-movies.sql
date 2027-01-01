# Write your MySQL query statement below
select * from Cinema where id%2 group by description having description != "boring" order by rating desc;
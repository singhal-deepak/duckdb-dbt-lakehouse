{{ config(materialized='view') }}

select *
--from read_csv_auto('data/customers.csv')
from read_parquet('data/customers.parquet')


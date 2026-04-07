with source as (
    select * from {{ source('my_dbt_db', 'raw_orders') }}
),
renamed as (
    select
        id          as order_id,
        customer    as customer_id,
        ordered_at  as order_date,
        store_id    as store_id,
        subtotal    as subtotal,
        tax_paid    as tax_paid,
        order_total as order_total
    from source
)
select * from renamed
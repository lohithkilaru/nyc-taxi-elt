with raw as (

    select
        source_file,
        count(*) as raw_rows
    from {{ ref('stg_yellow_trips') }}
    group by 1
    union all
    select
        source_file,
        count(*) as raw_rows
    from {{ ref('stg_green_trips') }}
    group by 1

),

validated as (

    select
        source_file,
        count(*) as validated_rows
    from {{ ref('int_trips_validated') }}
    group by 1

),

rejected as (

    select
        source_file,
        count(*) as rejected_rows
    from {{ ref('int_trip_rejects') }}
    group by 1

)

select
    r.source_file,
    r.raw_rows,
    coalesce(v.validated_rows, 0) as validated_rows,
    coalesce(j.rejected_rows, 0) as rejected_rows
from raw as r
left join validated as v on r.source_file = v.source_file
left join rejected as j on r.source_file = j.source_file
where r.raw_rows != coalesce(v.validated_rows, 0) + coalesce(j.rejected_rows, 0)

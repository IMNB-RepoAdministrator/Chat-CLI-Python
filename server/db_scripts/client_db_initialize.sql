drop table if exists client_table;

create table client_table (
    id integer primary key,
    token text unique not null,
    username text unique not null,
    online_status text not null
)
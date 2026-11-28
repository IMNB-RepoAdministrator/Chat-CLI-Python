drop table if exists client_table;

create table client_table (
    id integer primary key,
    token text unique not null,
    account_authed boolean not null
)
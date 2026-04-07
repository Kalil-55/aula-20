CREATE DATABASE IF NOT EXISTS Lja_1;

create table if not exists produtos(
id int primary key auto_increment,
descricao text not null,
quantidade int not null
);

insert into produtos (descricao, quantidade)
values("guaraná", 80);

select * from produtos;

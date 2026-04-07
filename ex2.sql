create table if not exists professores(
id int primary key auto_increment,
nome_professores varchar(60)
);

insert into professores (nome_professores)
values ( "Dr. giselda"),
 ( "Profa chalana"),
( "Ms. juan");

select * from professores;

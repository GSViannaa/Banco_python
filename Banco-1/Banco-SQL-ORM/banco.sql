.open banco.db
.mode table

drop table if exists conta;

create table conta(
	id integer primary key autoincrement,
	nome text not null,
	saldo real not null
); 

insert into conta values (null, 'Juliana', 100);
insert into conta values (null, 'Rodrigo', 200);
insert into conta values (null, 'Richard', 400);
insert into conta values (null, 'LP', 400);
 
use  university_db;

#Create operation
insert into students values
(126,'Raj','Male','Thane',1,2026);

#Update operation
update students 
set city = 'Mumbai'
where student_id = 126;

update students
set addmission_year = 2021
where student_id = 103;

#Delete operation
delete from students
where student_id = 105;

delete from enrollements
where student_id = 105;

#Read operation
select * from students;

select * from students 
where city = 'Mumbai';

select * from students
where student_name = 'Amit';

select student_name from students
where gender = 'Female';

select count(*) from students
where gender = 'Female';

select student_name from students
where gender = 'Female' and city = 'Mumbai';

select * from enrollements;

#Order by
select * from students
order by student_name; #ascending order

select * from students
order by student_name desc; #descending order

select * from enrollements
order by marks desc;

#Maximum(only for numeric values)
select max(marks) from enrollements;

#Minimum
select min(marks) from enrollements;

#Average
select avg(marks) from enrollements;

#Sum
select sum(marks) from enrollements;

#Group By
select dept_id,
count(*) as total_students
from students
group by dept_id;

select course_id,
avg(marks) as average
from enrollements
group by course_id;

select city,
count(*) as total_students
from students
group by city;

#Having
select dept_id,
count(*) as total_students
from students
group by dept_id
having count(*)>2;

select marks,
count(*) as 'marks>80'
from enrollements
group by marks
having marks>80;

#course which has avg mrks > 80
select course_id,
avg(marks)
from enrollements
group by course_id
having avg(marks)>80;

#Subqueries
select * from enrollements
where marks = (
	select max(marks)
	from enrollements
);

#select student from Amit's department
select * from students
where dept_id = (
	select dept_id
    from students
    where student_name = 'Amit'
);

#select student from Amit's city
select * from students
where city = (
	select city
    from students
    where student_name = 'Amit'
);

#Joins
select s.student_name,
	d.dept_name
from students s 
inner join departments d
on s.dept_id=d.dept_id;

select s.student_name,
	d.dept_name
from students s 
left join departments d
on s.dept_id=d.dept_id;

select s.student_name,
	d.dept_name
from students s 
right join departments d
on s.dept_id=d.dept_id;

#Multiple Joins
select s.student_name,
	c.course_name,
    e.marks
from students s 
join enrollements e
on s.student_id=e.student_id
join courses c
on c.course_id=e.course_id


Delimiter $$
CREATE PROCEDURE GetAllStudents()
BEGIN
    select * from Students;
END$$

delimiter ;

DELIMITER $$
CREATE PROCEDURE GetStudentsByDept(IN dep INT)
BEGIN
    SELECT *
    FROM Students
    WHERE dept_id=dep;
END $$

DELIMITER ;

#Execute:
CALL GetStudentsByDept(2);

CREATE DATABASE University_db;
USE University_db;

CREATE TABLE Departments(
	Dept_id INT PRIMARY KEY,
    Dept_name VARCHAR(50) UNIQUE NOT NULL,
    HOD VARCHAR(50)
);

CREATE TABLE Students(
	student_id INT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    gender ENUM('Male','Female'),
    city VARCHAR(50),
    dept_id INT,
    addmission_year INT,
    FOREIGN KEY(dept_id)
    REFERENCES Departments(dept_id)
);

CREATE TABLE Courses(
	course_id INT PRIMARY KEY,
	course_name VARCHAR(50),
    credits INT CHECK(credits BETWEEN 2 AND 6)    
);

CREATE TABLE Enrollements(
	enroll_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,
    marks INT CHECK(marks BETWEEN 0 AND 100),
    FOREIGN KEY(student_id)
    REFERENCES Students(student_id),
    FOREIGN KEY(course_id)
    REFERENCES Courses(course_id)
);

INSERT INTO Departments VALUES
(1,'Computer Engineering','Dr.Sharma'),
(2,'IT','Dr.Deshmukh'),
(3,'Mechanical','Dr.Kulkarni'),
(4,'Artificial Intelligence and Data Science','Dr.Joshi'),
(5,'Civil Engineering','Dr.Iyer'),
(6,'Mechanical Engineering','Dr.Kulkarni'),
(7,'Electrical Engineering','Dr.Deshmukh'),
(8,'Electronics and Telecommunication','Dr.Nair'),
(9,'CS','Dr.Sharma'),
(10,'Information Technology','Dr.Joshi'),
(11,'Chemical Engineering','Dr.Rao'),
(12,'Artificial Intelligence and Machine Learning','Dr.Menon'),
(13,'Data Science','Dr.Patwardhan'),
(14,'Instrumentation Engineering','Dr.Bhosale'),
(15,'Production Engineering','Dr.Shetty'),
(16,'Biomedical Engineering','Dr.Fernandes'),
(17,'Automobile Engineering','Dr.Gupta'),
(18,'Applied Sciences and Humanities','Dr.Pillai'),
(19,'Mathematics','Dr.Kapoor'),
(20,'Physics','Dr.Banerjee');

INSERT INTO Students VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Mumbai',1,2022),
(104,'Sneha','Female','Nagpur',3,2023),
(105,'Amit','Male','Nashik',2,2021),
(106,'Priya','Female','Pune',9,2022),
(107,'Rohan','Male','Mumbai',6,2021),
(108,'Sneha','Female','Thane',10,2023),
(109,'Aditya','Male','Nagpur',7,2022),
(110,'Kavya','Female','Kolhapur',12,2024),
(111,'Sahil','Male','Aurangabad',5,2021),
(112,'Pooja','Female','Nashik',8,2023),
(113,'Omkar','Male','Satara',11,2022),
(114,'Ananya','Female','Navi Mumbai',13,2024),
(115,'Vikram','Male','Solapur',14,2021),
(116,'Neha','Female','Ratnagiri',9,2022),
(117,'Harsh','Male','Jalgaon',15,2023),
(118,'Isha','Female','Mumbai',16,2024),
(119,'Kunal','Male','Pune',17,2021),
(120,'Tanvi','Female','Nagpur',10,2022),
(121,'Yash','Male','Thane',2,2023),
(122,'Riya','Female','Amravati',12,2024),
(123,'Siddharth','Male','Sangli',6,2022),
(124,'Shruti','Female','Latur',13,2021),
(125,'Pranav','Male','Kalyan',9,2023);


INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'OS',4),
(3,'JAVA PROGRAMMING',4),
(4,'PYTHON',4),
(5,'JAVA',4),
(6,'C PROGRAMMING',3),
(7,'DATA STRUCTURES',4),
(8,'DBMS',4),
(9,'OPERATING SYSTEMS',4),
(10,'COMPUTER NETWORKS',3),
(11,'MACHINE LEARNING',4),
(12,'ARTIFICIAL INTELLIGENCE',4),
(13,'WEB DEVELOPMENT',3),
(14,'CLOUD COMPUTING',3),
(15,'CYBER SECURITY',3),
(16,'DATA SCIENCE',4),
(17,'SOFTWARE ENGINEERING',3),
(18,'DISCRETE MATHEMATICS',4),
(19,'COMPUTER GRAPHICS',2),
(20,'BIG DATA ANALYTICS',3);

INSERT INTO Enrollements VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,76),
(5,105,1,82),
(6,106,4,91),
(7,107,2,67),
(8,108,5,74),
(9,109,3,58),
(10,110,11,88),
(11,111,6,63),
(12,112,8,79),
(13,113,7,71),
(14,114,16,94),
(15,115,9,55),
(16,116,12,86),
(17,117,10,69),
(18,118,13,77),
(19,119,14,62),
(20,120,15,84),
(21,121,17,73),
(22,122,11,90),
(23,123,18,66),
(24,124,16,81),
(25,125,20,78);

SELECT * FROM Departments;
SELECT * FROM Students;
SELECT * FROM Courses;
SELECT * FROM Enrollements;




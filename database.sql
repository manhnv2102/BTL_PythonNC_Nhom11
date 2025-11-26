-- 0) DB & settings
CREATE DATABASE IF NOT EXISTS studentmanagement
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE studentmanagement;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS Subject_Student;
DROP TABLE IF EXISTS Subject;
DROP TABLE IF EXISTS Student;
DROP TABLE IF EXISTS Class;
DROP TABLE IF EXISTS Major;
DROP TABLE IF EXISTS Department;
DROP TABLE IF EXISTS Account;
SET FOREIGN_KEY_CHECKS = 1;

CREATE TABLE IF NOT EXISTS Department (
  department_id   INT AUTO_INCREMENT PRIMARY KEY,
  department_name VARCHAR(100) NOT NULL,
  UNIQUE KEY uk_department_name (department_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Department (department_name) VALUES
('Công nghệ thông tin'),
('Kinh tế'),
('Du lịch'),
('Cơ Khí'),
('Điện tử');

CREATE TABLE IF NOT EXISTS Major (
  major_id   INT AUTO_INCREMENT PRIMARY KEY,
  major_name VARCHAR(100) NOT NULL,
  department_id INT NOT NULL,
  UNIQUE KEY uk_major_name (major_name),
  CONSTRAINT fk_major_department
    FOREIGN KEY (department_id) REFERENCES Department(department_id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Major (major_name, department_id) VALUES
('Công nghệ thông tin', 1),
('Kĩ thuật phần mềm', 1),
('Kinh tế quốc tế', 2),
('Kinh doanh quốc tế', 2),
('Quản trị khách sạn', 3),
('Quản trị nhà hàng và dịch vụ ăn uống', 3),
('Công nghệ kỹ thuật cơ khí', 4),
('Kỹ thuật cơ khí động lực', 4),
('Công nghệ kỹ thuật Điện tử - Viễn thông', 5),
('Công nghệ kỹ thuật Điện tử tự động', 5);

CREATE TABLE IF NOT EXISTS Class (
  class_id   INT AUTO_INCREMENT PRIMARY KEY,
  class_name VARCHAR(100) NOT NULL,
  major_id   INT NOT NULL,
  department_id INT NOT NULL,
  UNIQUE KEY uk_class_name (class_name),
  CONSTRAINT fk_class_major
    FOREIGN KEY (major_id) REFERENCES Major(major_id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_class_department
    FOREIGN KEY (department_id) REFERENCES Department(department_id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Class (class_name, major_id, department_id) VALUES
('2022CNTT01', 1, 1),
('2022CNTT02', 1, 1),
('2022CNTT03', 1, 1),

('2022KTPM01', 2, 1),
('2022KTPM02', 2, 1),
('2022KTPM03', 2, 1),

('2022KTQT01', 3, 2),
('2022KTQT02', 3, 2),
('2022KTQT03', 3, 2),

('2022KDQT01', 4, 2),
('2022KDQT02', 4, 2),
('2022KDQT03', 4, 2),

('2022QTKH01', 5, 3),
('2022QTKH02', 5, 3),

('2022NHAHANG01', 6, 3),
('2022NHAHANG02', 6, 3),

('2022CK01', 7, 4),
('2022CK02', 7, 4),

('2022CKDL01', 8, 4),
('2022CKDL02', 8, 4),

('2022DTVT01', 9, 5),
('2022DTVT02', 9, 5),

('2022DTTD01', 10, 5),
('2022DTTD02', 10, 5);

CREATE TABLE IF NOT EXISTS Student (
  student_id        CHAR(10) PRIMARY KEY,
  student_name      VARCHAR(50)  NOT NULL,
  student_birth     DATE         NOT NULL,
  student_address   VARCHAR(150),
  student_cccd      CHAR(12) UNIQUE,
  student_phone     VARCHAR(20),
  student_email     VARCHAR(100) UNIQUE,
  student_gender    ENUM('Nam','Nữ','Khác'),
  student_generation VARCHAR(10),
  student_image     VARCHAR(500),
  class_id          INT NOT NULL,
  major_id          INT NOT NULL,
  CONSTRAINT fk_student_major
    FOREIGN KEY (major_id) REFERENCES Major(major_id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_student_class
    FOREIGN KEY (class_id) REFERENCES Class(class_id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Student
(student_id, student_name, student_birth, student_address, student_cccd, student_phone,
 student_email, student_gender, student_generation, student_image, class_id, major_id)
VALUES
('2022606686','Nguyễn Viết Mạnh','2003-02-21','Gia lai','064203001077','0394170850',
 'manh.nv2102@gmail.com','Nam','K17','', 2, 1),

('2022602803','Trần Minh Hoàng','2003-05-12','Hà Nội','001204056495','0351234567',
 'hoang04@gmail.com','Nam','K17','', 2, 1),

('2022602804','Nguyễn Thu Hà','2004-01-20','Hà Nội','001204056496','0362345678',
 'ha05@gmail.com','Nữ','K17','', 2, 1),

('2022602805','Phạm Ngọc Anh','2003-11-05','Hà Nội','001204056497','0373456789',
 'anh06@gmail.com','Nữ','K16','', 2, 1),

('2022602806','Hoàng Trung Kiên','2002-09-08','Hà Nội','001204056498','0384567890',
 'kien07@gmail.com','Nam','K16','', 2, 1),

('2022602807','Đỗ Đức Mạnh','2003-02-14','Hà Nội','001204056499','0395678901',
 'manh08@gmail.com','Nam','K17','', 5, 3),

('2022602808','Lê Hải Nam','2004-07-19','Hải Phòng','001204056500','0326789012',
 'nam09@gmail.com','Nam','K17','', 5, 3),

('2022602809','Vũ Minh Châu','2003-03-11','Hà Nội','001204056501','0337890123',
 'chau10@gmail.com','Nữ','K16','', 5, 3),

('2022602810','Nguyễn Thị Hồng','2004-12-01','Hà Nội','001204056502','0348901234',
 'hong11@gmail.com','Nữ','K17','', 8, 4),

('2022602811','Phạm Quốc Khánh','2003-08-22','Hà Nội','001204056503','0359012345',
 'khanh12@gmail.com','Nam','K16','', 8, 4),

('2022602812','Lê Bảo Long','2004-09-30','Hà Nội','001204056504','0360123456',
 'long13@gmail.com','Nam','K17','', 8, 4),

('2022602813','Ngô Minh Đức','2002-10-06','Hà Nội','001204056505','0371234560',
 'duc14@gmail.com','Nam','K16','', 2, 1),

('2022602814','Bùi Phương Thảo','2003-04-18','Hà Nội','001204056506','0382345670',
 'thao15@gmail.com','Nữ','K17','', 5, 3),

('2022602815','Nguyễn Tùng Lâm','2004-03-27','Hà Nội','001204056507','0393456780',
 'lam16@gmail.com','Nam','K17','', 2, 1),

('2022602816','Hoàng Bích Ngọc','2003-06-15','Hà Nội','001204056508','0324567890',
 'ngoc17@gmail.com','Nữ','K16','', 5, 3),

('2022602817','Phạm Hữu Tài','2002-12-23','Hà Nội','001204056509','0335678901',
 'tai18@gmail.com','Nam','K15','', 8, 4),

('2022602818','Đặng Quốc Việt','2004-10-09','Hà Nội','001204056510','0346789012',
 'viet19@gmail.com','Nam','K17','', 2, 1),

('2022602819','Tạ Thu Trang','2003-01-19','Hà Nội','001204056511','0357890123',
 'trang20@gmail.com','Nữ','K16','', 5, 3),

('2022602820','Phan Lê Khôi','2004-05-05','Hà Nội','001204056512','0368901234',
 'khoi21@gmail.com','Nam','K17','', 2, 1),

('2022602821','Đỗ Tú Uyên','2003-07-07','Hà Nội','001204056513','0379012345',
 'uyen22@gmail.com','Nữ','K16','', 5, 3),

('2022602822','Nguyễn Hoài Nam','2004-02-02','Hà Nội','001204056514','0380123456',
 'nam23@gmail.com','Nam','K17','', 8, 4),

('2022602823','Trương Văn Sơn','2003-09-14','Hà Nội','001204056515','0391234567',
 'son24@gmail.com','Nam','K16','', 8, 4),

('2022602824','Trần Thanh Bình','2004-11-09','Hà Nội','001204056516','0322345678',
 'binh25@gmail.com','Nam','K17','', 2, 1),

('2022602825','Nguyễn Thu Hằng','2003-03-03','Hà Nội','001204056517','0333456789',
 'hang26@gmail.com','Nữ','K16','', 5, 3),

('2022602826','Đoàn Minh Huy','2004-06-28','Hà Nội','001204056518','0344567891',
 'huy27@gmail.com','Nam','K17','', 8, 4),

('2022602827','Phùng Gia Bảo','2003-02-13','Hà Nội','001204056519','0355678902',
 'bao28@gmail.com','Nam','K16','', 2, 1),

('2022602828','Đặng Thuỳ Trang','2004-01-08','Hà Nội','001204056520','0366789013',
 'trang29@gmail.com','Nữ','K17','', 5, 3),

('2022602829','Lương Tuấn Kiệt','2002-05-22','Hà Nội','001204056521','0377890124',
 'kiet30@gmail.com','Nam','K15','', 8, 4);

-- 5) Subject
CREATE TABLE IF NOT EXISTS Subject (
  subject_id     CHAR(10) PRIMARY KEY,
  subject_name   VARCHAR(100) NOT NULL,
  subject_credit INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Subject (subject_id, subject_name, subject_credit) VALUES
('PE6021','Bóng rổ', 1),
('FL6085','Tiếng Anh CNTT cơ bản 1', 5),
('BS6002','Giải tích', 3),
('LP6010','Triết học Mác-Lênin', 3),
('BM6091','Quản lý dự án', 2),
('IT6001','Nhập môn Công nghệ thông tin', 3),
('IT6002','Lập trình căn bản', 4),
('IT6003','Cấu trúc dữ liệu và giải thuật', 4),
('IT6004','Hệ quản trị cơ sở dữ liệu', 3),
('IT6005','Lập trình hướng đối tượng', 4),
('IT6006','Mạng máy tính', 3),
('IT6007','Hệ điều hành', 3),
('IT6008','Lập trình Python', 3),
('IT6009','Phân tích và thiết kế hệ thống', 3),
('KT6001','Kinh tế vi mô', 3),
('KT6002','Kinh tế vĩ mô', 3),
('KT6003','Marketing căn bản', 3),
('KT6004','Kế toán tài chính', 3),
('DL6001','Nghiệp vụ hướng dẫn du lịch', 3),
('DL6002','Tâm lý du khách', 2),
('CK6001','Vẽ kỹ thuật cơ khí', 3),
('CK6002','Nguyên lý máy', 3),
('CK6003','Công nghệ chế tạo máy', 4),
('DT6001','Điện tử cơ bản', 3),
('DT6002','Kỹ thuật số', 3),
('DT6003','Hệ thống nhúng', 4),
('PE6002','Bóng đá', 1),
('PE6003','Cầu lông', 1),
('PE6004','Bơi lội', 1);

CREATE TABLE IF NOT EXISTS Subject_Student (
  subject_id   CHAR(10) NOT NULL,
  student_id   CHAR(10) NOT NULL,
  ss_semester  VARCHAR(50) NOT NULL,
  score_regular FLOAT,
  score_midterm FLOAT,
  score_final   FLOAT,
  PRIMARY KEY (subject_id, student_id, ss_semester),
  CONSTRAINT fk_ss_subject
    FOREIGN KEY (subject_id) REFERENCES Subject(subject_id)
    ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT fk_ss_student
    FOREIGN KEY (student_id) REFERENCES Student(student_id)
    ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Subject_Student
(subject_id, student_id, ss_semester, score_regular, score_midterm, score_final)
VALUES
('IT6001','2022606686','HK1',8.5,9.0,9.5),
('IT6002','2022606686','HK1',8.0,8.0,9.0),
('BS6002','2022606686','HK1',7.5,8.0,8.0),
('FL6085','2022606686','HK2',9.0,9.5,9.0),
('LP6010','2022606686','HK2',8.5,9.0,9.0),
('IT6001','2022602803','HK1',8.0,8.5,9.0),
('IT6002','2022602803','HK1',7.5,8.0,8.5),
('BS6002','2022602803','HK1',7.0,8.0,8.0),
('FL6085','2022602803','HK2',8.5,9.0,9.5),
('IT6001','2022602804','HK1',7.5,8.0,8.0),
('IT6002','2022602804','HK1',8.0,8.5,9.0),
('BS6002','2022602804','HK2',7.0,7.5,8.0),
('LP6010','2022602804','HK2',8.5,8.5,9.0),
('IT6001','2022602805','HK1',8.0,8.5,8.5),
('IT6002','2022602805','HK1',7.0,7.5,8.0),
('BS6002','2022602805','HK2',7.5,8.0,8.0),
('FL6085','2022602805','HK2',8.5,9.0,9.0),
('IT6001','2022602806','HK1',7.0,7.5,8.0),
('IT6002','2022602806','HK1',7.5,8.0,8.5),
('BS6002','2022602806','HK2',7.0,7.0,7.5),
('LP6010','2022602806','HK2',8.0,8.5,8.5),
('IT6001','2022602813','HK1',8.0,8.5,9.0),
('IT6002','2022602813','HK1',7.0,8.0,8.0),
('FL6085','2022602813','HK2',8.5,8.5,9.0),
('IT6002','2022602815','HK1',8.0,8.5,9.0),
('IT6003','2022602815','HK1',7.0,7.5,8.0),
('BS6002','2022602815','HK2',7.0,8.0,8.0),
('IT6001','2022602818','HK1',8.0,8.0,8.5),
('IT6002','2022602818','HK1',7.5,7.5,8.0),
('FL6085','2022602818','HK2',8.5,9.0,9.0),
('IT6001','2022602820','HK1',7.0,7.5,8.0),
('IT6003','2022602820','HK1',7.5,8.0,8.0),
('BS6002','2022602820','HK2',7.0,8.0,7.5),
('IT6002','2022602824','HK1',8.0,8.5,9.0),
('BS6002','2022602824','HK2',7.5,7.5,8.0),
('LP6010','2022602824','HK2',8.0,8.0,9.0),
('IT6001','2022602827','HK1',7.0,7.0,7.5),
('IT6002','2022602827','HK1',7.5,8.0,8.0),
('BS6002','2022602827','HK2',7.0,7.5,8.0),
('KT6001','2022602807','HK1',8.0,8.5,9.0),
('KT6002','2022602807','HK1',7.5,8.0,8.5),
('BS6002','2022602807','HK2',7.0,7.5,8.0),
('LP6010','2022602807','HK2',8.0,8.5,9.0),
('KT6001','2022602808','HK1',7.5,8.0,8.0),
('KT6002','2022602808','HK1',7.0,7.5,8.0),
('BS6002','2022602808','HK2',7.5,8.0,8.0),
('LP6010','2022602808','HK2',8.5,8.5,9.0),
('KT6001','2022602809','HK1',8.0,8.0,8.5),
('KT6002','2022602809','HK1',7.5,8.0,8.0),
('BS6002','2022602809','HK2',7.0,7.5,7.5),
('LP6010','2022602809','HK2',8.0,8.5,8.5),
('KT6001','2022602814','HK1',8.5,8.5,9.0),
('BS6002','2022602814','HK2',7.0,7.5,8.0),
('KT6001','2022602816','HK1',7.5,8.0,8.0),
('BS6002','2022602816','HK2',7.0,7.5,7.5),
('KT6002','2022602819','HK1',7.0,7.5,8.0),
('LP6010','2022602819','HK2',8.0,8.5,8.5),
('KT6002','2022602821','HK1',8.0,8.5,9.0),
('LP6010','2022602821','HK2',8.0,8.5,9.0),
('KT6001','2022602825','HK1',7.0,7.5,8.0),
('BS6002','2022602825','HK2',7.5,8.0,8.0),
('KT6001','2022602828','HK1',8.0,8.0,8.5),
('LP6010','2022602828','HK2',8.5,9.0,9.0),
('KT6003','2022602810','HK1',8.0,8.5,9.0),
('BM6091','2022602810','HK1',7.5,8.0,8.5),
('BS6002','2022602810','HK2',7.0,7.5,8.0),
('LP6010','2022602810','HK2',8.0,8.5,9.0),
('KT6003','2022602811','HK1',7.5,8.0,8.0),
('KT6004','2022602811','HK1',7.0,7.5,8.0),
('BM6091','2022602811','HK2',8.0,8.5,8.5),
('KT6003','2022602812','HK1',8.0,8.0,8.5),
('BM6091','2022602812','HK1',7.5,8.0,8.0),
('BS6002','2022602812','HK2',7.0,7.5,7.5),
('KT6003','2022602817','HK1',7.0,7.0,7.5),
('BM6091','2022602817','HK1',7.5,8.0,8.0),
('LP6010','2022602817','HK2',8.0,8.5,8.5),
('KT6004','2022602822','HK1',8.0,8.5,9.0),
('BM6091','2022602822','HK1',7.5,8.0,8.5),
('KT6003','2022602823','HK1',7.5,8.0,8.0),
('BS6002','2022602823','HK2',7.0,7.5,8.0),
('KT6004','2022602826','HK1',7.0,7.5,8.0),
('LP6010','2022602826','HK2',8.0,8.5,9.0),
('BM6091','2022602829','HK1',7.0,7.5,8.0),
('BS6002','2022602829','HK2',7.5,8.0,8.0);

CREATE TABLE IF NOT EXISTS Account (
  account_id INT AUTO_INCREMENT PRIMARY KEY,
  account_username VARCHAR(30) UNIQUE,
  account_password VARCHAR(50),
  account_name     VARCHAR(50)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO Account (account_username, account_password, account_name) VALUES
('admin','123456','Nguyễn Viết Mạnh'),
('admin2','123456','Nguyễn Hải Triều'),
('admin3','123456','Nguyễn Minh Quang'),
('admin4','123456','Phạm Hữu Vương'),
('admin5','123456','Nguyễn Huy Khởi'),
('admin6','123456','Chu Phú Thành');

SELECT * FROM Department;
SELECT * FROM Major;
SELECT * FROM Class;
SELECT * FROM Student;
SELECT * FROM Subject;
SELECT * FROM Subject_Student;
SELECT * FROM Account;

SELECT c.class_id, c.class_name, m.major_id, m.major_name, d.department_id, d.department_name
FROM Class c
JOIN Major m ON m.major_id = c.major_id
JOIN Department d ON d.department_id = m.department_id;

SELECT s.*, c.class_name, m.major_name, d.department_name
FROM Student s
JOIN Class c ON s.class_id = c.class_id
JOIN Major m ON s.major_id = m.major_id
JOIN Department d ON m.department_id = d.department_id;

-- Tính GPA (theo công thức trong code Python)
SELECT
  s.student_id, s.student_name,
  SUM(
    CASE
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 8.5 THEN 4
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 8.0 THEN 3.5
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 7.0 THEN 3
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 6.5 THEN 2.5
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 5.5 THEN 2
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 5.0 THEN 1.5
      WHEN ss.score_regular*0.2 + ss.score_midterm*0.3 + ss.score_final*0.5 >= 4.0 THEN 1
      ELSE 0
    END * sub.subject_credit
  ) / NULLIF(SUM(sub.subject_credit), 0) AS gpa
FROM Student s
LEFT JOIN Subject_Student ss ON ss.student_id = s.student_id
LEFT JOIN Subject sub ON sub.subject_id = ss.subject_id
GROUP BY s.student_id, s.student_name;

-- Index
CREATE INDEX idx_student_name ON Student(student_name);

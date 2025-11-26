import mysql.connector


class StudentModel:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='123456',
            database='studentManagement',
            port=3306
        )
        self.cursor = self.connection.cursor()

    def get_account(self, tuple_us_pw):
        cursor = self.connection.cursor()
        query = """
      Select * from Account
      WHERE account_username = %s and
      account_password = %s;
      """
        cursor.execute(query, tuple_us_pw)
        account = cursor.fetchall()
        cursor.close()
        return account

    def get_account_name_by_account_us(self, tuple_account_name):
        cursor = self.connection.cursor()
        query = """
      Select account_name from Account
      WHERE account_username = %s;
      """
        cursor.execute(query, tuple_account_name)
        account_name = cursor.fetchall()
        cursor.close()
        return account_name

    def get_all_students(self):
        query = """
            SELECT 
                s.student_id,
                s.student_name,
                s.student_gender,
                s.student_birth,
                s.student_generation,
                m.major_name,
                c.class_name,

                -- GPA (nếu không có môn thì = 0)
                COALESCE(g.gpa, 0) AS gpa,

                -- Xếp loại theo GPA
                CASE
                    WHEN COALESCE(g.gpa, 0) >= 3.6 THEN 'Xuất sắc'
                    WHEN COALESCE(g.gpa, 0) >= 3.2 THEN 'Giỏi'
                    WHEN COALESCE(g.gpa, 0) >= 2.5 THEN 'Khá'
                    WHEN COALESCE(g.gpa, 0) >= 2.0 THEN 'Trung bình'
                    ELSE 'Yếu'
                END AS rating

            FROM Student s
            JOIN Major m ON s.major_id = m.major_id
            JOIN Class c ON s.class_id = c.class_id

            -- Sub-query tính GPA cho từng sinh viên
            LEFT JOIN (
                SELECT
                    ss.student_id,
                    ROUND(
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
                        ) / NULLIF(SUM(sub.subject_credit), 0),
                        2
                    ) AS gpa
                FROM Subject_Student ss
                JOIN Subject sub ON sub.subject_id = ss.subject_id
                GROUP BY ss.student_id
            ) g ON g.student_id = s.student_id;
        """

        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_all_fields_students(self, criteria, data):
        """
        Lấy danh sách sinh viên theo tiêu chí (student_id, student_name,
        major_name, student_generation, class_name, rating...).
        """

        # Chỉ cho phép filter theo các cột hợp lệ để tránh lỗi / injection
        allowed_cols = [
            "student_id",
            "student_name",
            "student_generation",
            "major_name",
            "class_name",
            "rating"
        ]
        if criteria not in allowed_cols:
            raise ValueError(f"Tiêu chí không hợp lệ: {criteria}")

        query = f"""
            SELECT *
            FROM (
                SELECT 
                    s.student_id,
                    s.student_name,
                    s.student_gender,
                    s.student_birth,
                    s.student_generation,
                    m.major_name,
                    c.class_name,

                    -- GPA (nếu không có môn thì = 0)
                    COALESCE(g.gpa, 0) AS gpa,

                    -- Xếp loại theo GPA
                    CASE
                        WHEN COALESCE(g.gpa, 0) >= 3.6 THEN 'Xuất sắc'
                        WHEN COALESCE(g.gpa, 0) >= 3.2 THEN 'Giỏi'
                        WHEN COALESCE(g.gpa, 0) >= 2.5 THEN 'Khá'
                        WHEN COALESCE(g.gpa, 0) >= 2.0 THEN 'Trung bình'
                        ELSE 'Yếu'
                    END AS rating

                FROM Student s
                JOIN Major m ON s.major_id = m.major_id
                JOIN Class c ON s.class_id = c.class_id

                -- Sub-query tính GPA cho từng sinh viên
                LEFT JOIN (
                    SELECT
                        ss.student_id,
                        ROUND(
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
                            ) / NULLIF(SUM(sub.subject_credit), 0),
                            2
                        ) AS gpa
                    FROM Subject_Student ss
                    JOIN Subject sub ON sub.subject_id = ss.subject_id
                    GROUP BY ss.student_id
                ) g ON g.student_id = s.student_id
            ) AS student_data
            WHERE student_data.{criteria} = %s;
        """

        self.cursor.execute(query, (data,))
        students = self.cursor.fetchall()
        return students

    def get_student_by_id(self, student_id):
        query = f"""Select student_id, student_name, student_birth, student_address,
      student_cccd,student_phone, student_email, student_gender,student_generation, 
      student_image, Major.major_name, Class.class_name, Department.department_name 
            from Student 
            Join Major on Student.major_id = Major.major_id
            Join Class on Student.class_id = Class.class_id
            Join Department on Department.department_id = Class.department_id
            Where Student.student_id = {student_id}"""
        self.cursor.execute(query)
        student = self.cursor.fetchall()
        return student[0]

    def get_department_name(self):
        query = """Select department_name from Department"""
        self.cursor.execute(query)
        department_name = self.cursor.fetchall()
        return department_name

    def get_class_name(self):
        query = """Select class_name from Class"""
        self.cursor.execute(query)
        class_name = self.cursor.fetchall()
        return class_name

    def get_major_name(self):
        query = """Select major_name from Major"""
        self.cursor.execute(query)
        major_name = self.cursor.fetchall()
        return major_name

    def get_student_name_by_id(self, tuple_student_id):
        cursor = self.connection.cursor()
        query = """
               SELECT student_name
               FROM Student
               WHERE student_id = %s"""
        cursor.execute(query, tuple_student_id)
        student_name = cursor.fetchall()
        cursor.close()
        return student_name

    def get_student_by_cccd(self, tuple_student_cccd):
        cursor = self.connection.cursor()
        query = """
               SELECT student_name
               FROM Student
               WHERE student_cccd = %s"""
        cursor.execute(query, tuple_student_cccd)
        student = cursor.fetchall()
        cursor.close()
        return student

    def get_student_by_email(self, tuple_student_email):
        cursor = self.connection.cursor()
        query = """
               SELECT student_name
               FROM Student
               WHERE student_email = %s"""
        cursor.execute(query, tuple_student_email)
        student = cursor.fetchall()
        cursor.close()
        return student

    def get_subject_name_credit_by_id(self, tuple_subject_id):
        cursor = self.connection.cursor()
        query = """SELECT subject_name, subject_credit FROM SUBJECT
                  WHERE subject_id = %s"""
        cursor.execute(query, tuple_subject_id)
        subject_name_credit = cursor.fetchall()
        cursor.close()
        return subject_name_credit

    def get_gpa(self):
        query = """
            SELECT
                student.student_id,
                COALESCE(
                    ROUND(
                        SUM(
                            CASE
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 8.5 THEN 4
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 8 THEN 3.5
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 7 THEN 3
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 6.5 THEN 2.5
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 5.5 THEN 2
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 5 THEN 1.5
                                WHEN subject_student.score_regular*0.2 
                                   + subject_student.score_midterm*0.3
                                   + subject_student.score_final*0.5 >= 4 THEN 1
                                ELSE 0
                            END * subject.subject_credit
                        ) 
                        / NULLIF(SUM(subject.subject_credit), 0), 2
                    ),
                    0
                ) AS gpa
            FROM Student
            LEFT JOIN subject_student ON subject_student.student_id = student.student_id
            LEFT JOIN subject ON subject.subject_id = subject_student.subject_id
            GROUP BY student.student_id;
        """

        self.cursor.execute(query)
        gpa_each_student = self.cursor.fetchall()
        return gpa_each_student

    def get_id_by_name(self, talbe_name, name):
        cursor = self.connection.cursor()
        query = f"""Select {talbe_name}.{talbe_name}_id
               From {talbe_name}
               Where {talbe_name}_name = '{name}'
               """
        cursor.execute(query)
        id = cursor.fetchone()
        cursor.close()
        return id

    def get_subject_by_id_semester(self, tuple_id_semester):
        cursor = self.connection.cursor()
        query = """
        Select 
            main.subject_id, 
            main.subject_name, 
            main.ss_semester,
            main.subject_credit,
            main.score_regular, 
            main.score_midterm, 
            main.score_final,
            ROUND(main.dtb, 2) AS dtb,            -- ✅ làm tròn 2 số thập phân
            Case
                When main.dtb >= 8.5 then 'A'
                When main.dtb >= 8.0 then 'B+'
                When main.dtb >= 7.0 then 'B'
                When main.dtb >= 6.5 then 'C+'
                When main.dtb >= 5.5 then 'C'
                When main.dtb >= 5 then 'D+'
                When main.dtb >= 4 then 'D'
                else 'F'
            end as Xeploai
        From
            (select 
                student.student_id,
                subject.subject_id, 
                subject.subject_name, 
                subject.subject_credit,
                subject_student.ss_semester,
                subject_student.score_regular, 
                subject_student.score_midterm,
                subject_student.score_final,
                (subject_student.score_regular*0.2 
                 + subject_student.score_midterm*0.3 
                 + subject_student.score_final*0.5) as dtb
            From Student
            Join Subject_Student 
                on Subject_Student.student_id = student.student_id
            Join Subject 
                on Subject.Subject_id = Subject_student.subject_id
            ) as main
        WHERE main.student_id = %s
        """

        if tuple_id_semester[1] == 'Tất cả':
            cursor.execute(query, (tuple_id_semester[0],))
        else:
            query += """ and main.ss_semester = %s; """
            cursor.execute(query, tuple_id_semester)

        subject = cursor.fetchall()
        cursor.close()
        return subject

    def add_student(self, tuple_student):
        cursor = self.connection.cursor()
        query = f"""Insert into Student
      values
      {tuple_student}
      """
        print(query)
        self.cursor.execute(query)
        self.connection.commit()
        cursor.close()

    def update_student(self, tuple_student):
        cursor = self.connection.cursor()
        query = """
      Update Student
      Set student_name = %s, student_birth = %s, student_address = %s,
      student_cccd = %s, student_phone = %s, student_email = %s, 
      student_gender = %s, student_generation = %s, student_image = %s,
      class_id = %s, major_id = %s
      Where student_id = %s
      """
        cursor.execute(query, tuple_student)
        self.connection.commit()
        cursor.close()

    def delete_student(self, student_id):
        cursor = self.connection.cursor()
        query = """DELETE FROM STUDENT
                  WHERE student_id = %s
                  """
        cursor.execute(query, student_id)
        self.connection.commit()
        cursor.close()

    def get_id_subject(self):
        cursor = self.connection.cursor()
        query = """SELECT subject_id FROM SUBJECT"""
        cursor.execute(query)
        subjects_id = cursor.fetchall()
        cursor.close()
        return subjects_id

    def add_subject_student(self, tuple_new_subject_student):
        cursor = self.connection.cursor()
        query = f"""
      INSERT INTO SUBJECT_STUDENT
      VALUES 
      {tuple_new_subject_student}
      """
        cursor.execute(query)
        self.connection.commit()
        cursor.close()

    def get_subject_student(self, tuple_subject_student_semester):
        cursor = self.connection.cursor()
        query = """Select * from Subject_student
                  WHERE subject_id = %s
                  and student_id = %s
                  and ss_semester = %s;"""
        cursor.execute(query, tuple_subject_student_semester)
        result = cursor.fetchall()
        cursor.close()
        return result

    def update_subject_student(self, tuple_subject_student):
        cursor = self.connection.cursor()
        query = """UPDATE SUBJECT_STUDENT
      SET score_regular = %s,
      score_midterm = %s, 
      score_final = %s
      WHERE Subject_id = %s and
      student_id = %s and
      ss_semester = %s;
      """
        cursor.execute(query, tuple_subject_student)
        self.connection.commit()
        cursor.close()

    def delete_subject_student(self, tuple_subject_student):
        cursor = self.connection.cursor()
        query = """DELETE FROM SUBJECT_STUDENT
                  WHERE subject_id = %s and
                        student_id = %s and
                        ss_semester = %s;"""
        cursor.execute(query, tuple_subject_student)
        self.connection.commit()
        cursor.close()

    def close(self):
        self.cursor.close()
        self.connection.close()


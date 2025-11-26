from views import LoginView, AdminDashboardView, StudentView, SubjectView, TopLeveSubjectlView,StatisticsView
from model import StudentModel
import tkinter as tk
from PIL import Image, ImageTk
from tkinter import filedialog, messagebox
import pandas as pd
from fpdf import FPDF
import os
import re

IMAGE_W = 100
IMAGE_H = 150


class AppController:
    def __init__(self, root):
        self.root = root
        self.root.title('Student Management')
        self.root.geometry("1280x800")
        self.root.resizable(True, True)

        # Cấu hình khung chính để co giãn
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.configure(bg='#C8EBF3')

        # Model Student
        self.student_model = StudentModel()

        self.image_path = None

        self.show_login_view('<Button-1>')
        # self.show_admin_dashboard_view('<Button-1>')
        # self.show_student_view('<Button-1>')

    def show_login_view(self, event):
        self.clear_frame()
        self.login_view = LoginView(self.root)
        self.login_view.grid(row=0, column=0, sticky="nsew")  # rất quan trọng
        self.root.update_idletasks()
        self.login_view.checkbtn_showpw.bind('<Button-1>', self.show_password)
        self.login_view.btn_login.bind('<Button-1>', self.valid_account)

    def valid_account(self, event):
        self.user_name = self.login_view.ent_us.get()
        password = self.login_view.ent_pw.get()
        if self.user_name.strip() == '' or password.strip == '':
            messagebox.showwarning('Lỗi', 'Dữ liệu không hợp lệ')
        else:
            account = self.student_model.get_account((self.user_name, password))
            if len(account) != 0:
                self.show_admin_dashboard_view('<Button-1>')
            else:
                messagebox.showwarning('Lỗi', 'Tài khoản hoặc mật khẩu không chính xác')

    def validate_student_form(self):
        """Kiểm tra hợp lệ các ô nhập liệu của form sinh viên."""
        # Lấy giá trị & strip khoảng trắng
        student_id       = self.student_view.ent_id.get().strip()
        student_name     = self.student_view.ent_name.get().strip()
        student_birth    = self.student_view.date_birth.get().strip()
        student_address  = self.student_view.ent_address.get().strip()
        student_cccd     = self.student_view.ent_cccd.get().strip()
        student_phone    = self.student_view.ent_phone.get().strip()
        student_email    = self.student_view.ent_email.get().strip()
        student_gender   = self.student_view.gender.get().strip()
        student_department = self.student_view.department.get().strip()
        student_major    = self.student_view.major.get().strip()
        student_class    = self.student_view.classs.get().strip()
        student_gen      = self.student_view.gen.get().strip()

        # 1. Mã sinh viên: bắt buộc, 6 chữ số
        if not student_id:
            return False, "Mã sinh viên không được để trống."
        if not (student_id.isdigit() and len(student_id) == 10):
            return False, "Mã sinh viên phải gồm đúng 10 chữ số."

        # 2. Họ và tên: bắt buộc, là chuỗi chữ + khoảng trắng
        if not student_name:
            return False, "Họ và tên không được để trống."
        # Cho phép chữ cái có dấu + khoảng trắng
        if not re.fullmatch(r"[A-Za-zÀ-ỹà-ỹ\s]+", student_name):
            return False, "Họ và tên chỉ được chứa chữ cái và khoảng trắng."

        # 3. Ngày sinh: bắt buộc (DateEntry gần như luôn có, nhưng vẫn check)
        if not student_birth:
            return False, "Ngày sinh không được để trống."

        # 4. Địa chỉ: bắt buộc
        if not student_address:
            return False, "Địa chỉ không được để trống."

        # 5. CCCD: bắt buộc, 12 chữ số (theo chuẩn VN)
        if not student_cccd:
            return False, "CCCD không được để trống."
        if not (student_cccd.isdigit() and len(student_cccd) == 12):
            return False, "CCCD phải gồm đúng 12 chữ số."

        # 6. Số điện thoại: bắt buộc, 10 chữ số
        if not student_phone:
            return False, "Số điện thoại không được để trống."
        if not (student_phone.isdigit() and len(student_phone) == 10):
            return False, "Số điện thoại phải gồm đúng 10 chữ số."

        # 7. Email: bắt buộc, đúng định dạng cơ bản
        if not student_email:
            return False, "Email không được để trống."
        # Regex email đơn giản
        if not re.fullmatch(r"[^@]+@[^@]+\.[^@]+", student_email):
            return False, "Email không đúng định dạng (ví dụ: ten@gmail.com)."

        # 8. Giới tính
        if student_gender not in ("Nam", "Nữ", "Khác"):
            return False, "Giới tính không hợp lệ."

        # 9. Khoa / Chuyên ngành / Lớp / Khóa: bắt buộc chọn
        if not student_department:
            return False, "Vui lòng chọn Khoa."
        if not student_major:
            return False, "Vui lòng chọn Chuyên ngành."
        if not student_class:
            return False, "Vui lòng chọn Lớp."
        if not student_gen:
            return False, "Vui lòng chọn Khóa."

        # Nếu tất cả đều ok
        return True, ""

    def show_admin_dashboard_view(self, event):
        self.clear_frame()
        self.admin_dashboard_view = AdminDashboardView(self.root)
        self.set_welcome(self.user_name)

        # QUAN TRỌNG: cho view tràn hết window
        self.admin_dashboard_view.grid(row=0, column=0, sticky="nsew")
        self.root.update_idletasks()

        self.admin_dashboard_view.btn_students.bind('<Button-1>', self.show_student_view)
        self.admin_dashboard_view.btn_result.bind('<Button-1>', self.show_subject_view)
        self.admin_dashboard_view.btn_logout.bind('<Button-1>', self.dashboard_logout)

    def set_welcome(self, user_name):
        account_name = self.student_model.get_account_name_by_account_us((user_name,))[0][0]
        self.admin_dashboard_view.lbl_welcome.config(text=f'Welcome {account_name}')

    def show_student_view(self, event):
        self.clear_frame()
        self.student_view = StudentView(self.root)
        self.student_view.grid(row=0, column=0, sticky='nsew')
        # self.student_view.configure(width=400, height=200)
        self.root.update_idletasks()

        # Event Listener
        self.student_view.tree.bind('<<TreeviewSelect>>', self.on_select_student_view)
        self.student_view.btn_showall.bind('<Button-1>', self.get_all_students)
        self.student_view.btn_select_image.bind('<Button-1>', self.on_select_image)
        self.student_view.student_btn_add.bind('<Button-1>', self.add_student)
        self.student_view.student_btn_update.bind('<Button-1>', self.update_student)
        self.student_view.student_btn_delete.bind('<Button-1>', self.delete_student)
        self.student_view.btn_export.bind('<Button-1>', self.export_file_student)
        self.student_view.student_btn_refresh.bind('<Button-1>', self.refresh_infor)
        self.student_view.student_btn_back.bind('<Button-1>', self.studentview_back_dashboard)
        self.student_view.btn_find.bind('<Button-1>', self.find_student)
        self.student_view.btn_sort.bind('<Button-1>', self.sort_students)
        self.student_view.btn_reset.bind('<Button-1>', self.reset_filters_students)
        self.student_view.btn_export_pdf.bind('<Button-1>', self.export_students_pdf)
        self.student_view.btn_stats.bind('<Button-1>', self.show_statistics_view)

        # Sort heading
        self.student_view.tree.heading('stt', command=lambda: self.sort_heading(self.student_view.tree, 'stt', False))
        self.student_view.tree.heading('student_id',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'student_id', False))
        self.student_view.tree.heading('name', command=lambda: self.sort_heading(self.student_view.tree, 'name', False))
        self.student_view.tree.heading('gender',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'gender', False))
        self.student_view.tree.heading('birth',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'birth', False))
        self.student_view.tree.heading('generation',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'generation', False))
        self.student_view.tree.heading('major',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'major', False))
        self.student_view.tree.heading('class',
                                       command=lambda: self.sort_heading(self.student_view.tree, 'class', False))
        self.student_view.tree.heading('gpa', command=lambda: self.sort_heading(self.student_view.tree, 'gpa', False))

        # Add value combobox_department
        department_name = self.student_model.get_department_name()
        department_name = [i[0] for i in department_name]
        self.student_view.combo_department['values'] = department_name
        self.student_view.combo_department.current(0)

        # Add value combobox_class
        class_name = self.student_model.get_class_name()
        class_name = [i[0] for i in class_name]
        self.student_view.combo_class['values'] = class_name
        self.student_view.combo_class.current(0)

        # Add value combobox_major
        major_name = self.student_model.get_major_name()
        major_name = [i[0] for i in major_name]
        self.student_view.combo_major['values'] = major_name
        self.student_view.combo_major.current(0)

    def show_password(self, event):
        if self.login_view.show_pw.get():
            self.login_view.ent_pw.config(show='*')
        else:
            self.login_view.ent_pw.config(show='')

    def find_student(self, event):
        # Get data
        find_criteria = self.student_view.find.get()
        find_data = self.student_view.ent_find.get()

        # Check criteria
        if find_criteria == 'Mã sinh viên':
            find_criteria = "student_id"
        elif find_criteria == 'Tên sinh viên':
            find_criteria = "student_name"
        elif find_criteria == 'Chuyên ngành':
            find_criteria = "major_name"
        elif find_criteria == 'Khóa':
            find_criteria = "student_generation"
        elif find_criteria == 'Lớp':
            find_criteria = "class_name"
        elif find_criteria == "Xếp loại":
            find_criteria = "rating"

        # Query
        students = self.student_model.get_all_fields_students(find_criteria, find_data)

        # Delete item in tree
        for item in self.student_view.tree.get_children():
            self.student_view.tree.delete(item)

        # Format birth Y/D/M -> M/D/Y
        for i in range(len(students)):
            students[i] = list(students[i])
            for j in range(len(students[i])):
                if j == 3:
                    students[i][j] = self.format_birth(str(students[i][j]))
        # print(students)
        # Push value to Tree
        for i in range(len(students)):
            self.student_view.tree.insert('', tk.END, values=((i + 1,) + tuple(students[i])))

    def sort_students(self, event):
        """Sắp xếp Treeview theo lựa chọn ở combo_sort."""
        criteria = self.student_view.sort.get()

        # Xác định cột và thứ tự
        col = None
        reverse = False

        if criteria == "Tên (A-Z)":
            col = "name"
            reverse = False
        elif criteria == "Tên (Z-A)":
            col = "name"
            reverse = True
        elif criteria == "GPA (Cao-thấp)":
            col = "gpa"
            reverse = True
        elif criteria == "GPA (Thấp-Cao)":
            col = "gpa"
            reverse = False
        else:
            return  # không chọn gì thì thôi

        # Lấy dữ liệu hiện tại trong Treeview
        items = list(self.student_view.tree.get_children())
        data = []

        # Hàm lấy tên riêng (từ cuối)
        def last_name(full_name: str) -> str:
            full_name = full_name.strip()
            if not full_name:
                return ""
            parts = full_name.split()
            return parts[-1].lower()  # dùng lower để sort không phân biệt hoa/thường

        for iid in items:
            value = self.student_view.tree.set(iid, col)

            if col == "gpa":
                # GPA cần cast sang float để sort đúng
                try:
                    value_key = float(value)
                except ValueError:
                    value_key = 0.0
            elif col == "name":
                # Sắp xếp theo TÊN RIÊNG (từ cuối)
                value_key = last_name(value)
            else:
                value_key = value

            data.append((value_key, iid))

        # Sắp xếp
        data.sort(reverse=reverse)

        # Move lại các dòng theo thứ tự mới
        for index, (_, iid) in enumerate(data):
            self.student_view.tree.move(iid, '', index)

        # Cập nhật lại cột STT cho đẹp
        for index, iid in enumerate(self.student_view.tree.get_children(), start=1):
            self.student_view.tree.set(iid, 'stt', index)

    def show_subject_view(self, event):
        self.clear_frame()
        self.subject_view = SubjectView(self.root)
        self.subject_view.grid(row=0, column=0, sticky='nsew')
        # self.subject_view.configure(width=400, height=200)
        self.root.update_idletasks()

        # Eveny Listener
        self.subject_view.btn_find.bind('<Button-1>', self.get_subject_by_id_semester)
        self.subject_view.btn_add_subject.bind('<Button-1>', self.show_form_subject_add)
        self.subject_view.btn_update_subject.bind('<Button-1>', self.show_form_subject_update)
        self.subject_view.btn_delete_subject.bind('<Button-1>', self.delete_subject_student)
        self.subject_view.btn_export.bind('<Button-1>', self.export_file_subject)
        self.subject_view.btn_export_pdf.bind('<Button-1>', self.export_file_subject_pdf)
        self.subject_view.btn_back.bind('<Button-1>', self.subjectview_back_dashboard)
        self.subject_view.tree.bind('<<TreeviewSelect>>', self.on_selected_subject_student_view)


        # Sort heading
        self.subject_view.tree.heading('stt', command=lambda: self.sort_heading(self.subject_view.tree, 'stt', False))
        self.subject_view.tree.heading('subject_id',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'subject_id', False))
        self.subject_view.tree.heading('subject_name',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'subject_name', False))
        self.subject_view.tree.heading('semester',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'semester', False))
        self.subject_view.tree.heading('subject_credit',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'subject_credit',
                                                                         False))
        self.subject_view.tree.heading('score_regular',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'score_regular',
                                                                         False))
        self.subject_view.tree.heading('score_midterm',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'score_midterm',
                                                                         False))
        self.subject_view.tree.heading('score_final',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'score_final', False))
        self.subject_view.tree.heading('score_avarage',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'score_avarage',
                                                                         False))
        self.subject_view.tree.heading('rating',
                                       command=lambda: self.sort_heading(self.subject_view.tree, 'rating', False))

    def reset_filters_students(self, event):
        """Làm mới ô tìm kiếm, combobox tìm kiếm & sắp xếp, và reload danh sách."""
        # Xoá nội dung ô tìm kiếm
        self.student_view.ent_find.delete(0, tk.END)

        # Reset combobox 'Tìm kiếm theo' về lựa chọn đầu
        if self.student_view.combo_find['values']:
            self.student_view.combo_find.current(0)

        # Reset combobox 'Sắp xếp' về lựa chọn đầu
        if self.student_view.combo_sort['values']:
            self.student_view.combo_sort.current(0)

        # Xoá chọn trên Treeview
        for iid in self.student_view.tree.selection():
            self.student_view.tree.selection_remove(iid)

        # Load lại toàn bộ sinh viên
        self.get_all_students('<Button-1>')

    def export_students_pdf(self, event):
        data = []
        # Lấy dữ liệu hiện tại trong treeview
        for item in self.student_view.tree.get_children():
            value_item = self.student_view.tree.item(item, 'values')
            data.append(value_item)

        if not data:
            messagebox.showwarning("Lỗi", "Không có dữ liệu để xuất!")
            return

        # Thêm cả cột Xếp loại
        columns_name = [
            'STT', 'Mã sinh viên', 'Họ và tên', 'Giới tính', 'Ngày sinh',
            'Khóa', 'Chuyên ngành', 'Lớp', 'GPA', 'Xếp loại'
        ]

        # Hộp thoại lưu file – chỉ PDF
        file_path = filedialog.asksaveasfilename(
            defaultextension='.pdf',
            filetypes=[("PDF files", "*.pdf")]
        )

        if not file_path:
            return

        try:
            pdf = FPDF()
            pdf.add_page()
            # Thêm font hỗ trợ Unicode
            pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
            pdf.set_font("DejaVu", size=10)
            pdf.cell(0, 10, txt="Danh Sách Sinh Viên", ln=True, align="C")
            pdf.ln(10)

            # Heading
            pdf.set_font("DejaVu", size=6)

            # Tính độ rộng cột cho vừa trang
            page_width = pdf.w - 2 * pdf.l_margin
            col_width = page_width / len(columns_name)

            for heading in columns_name:
                pdf.cell(col_width, 8, txt=str(heading), border=1, align='C')
            pdf.ln(8)

            # Body
            for row in data:
                for cell_data in row:
                    pdf.cell(col_width, 8, str(cell_data), border=1, align='C')
                pdf.ln(8)

            # Export
            pdf.output(file_path)
            messagebox.showinfo('Thành công', 'Xuất PDF thành công')
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất PDF:\n{e}")

    def show_form_subject_add(self, event):
        self.form_subject_view = TopLeveSubjectlView(self.subject_view)
        self.form_subject_view.geometry('800x500')

        # Event Listener
        self.form_subject_view.combo_subject_id.bind('<<ComboboxSelected>>', self.set_value_by_subject_id)
        self.form_subject_view.ent_student_id.bind('<FocusOut>', self.set_value_by_student_id)
        self.form_subject_view.btn_add_confirm.bind('<Button-1>', self.add_subject_student)
        self.form_subject_view.btn_add_cancel.bind('<Button-1>', lambda event: self.form_subject_view.destroy())
        # Set value in combobox
        # Subject_id
        subjects_id = self.student_model.get_id_subject()
        subjects_id = [i[0] for i in subjects_id]
        self.form_subject_view.combo_subject_id['values'] = subjects_id
        self.form_subject_view.combo_subject_id.current(0)

    def show_form_subject_update(self, event):
        self.form_subject_view = TopLeveSubjectlView(self.subject_view)
        self.form_subject_view.geometry('800x500')

        # Event Listerner
        self.form_subject_view.btn_add_confirm.bind('<Button-1>', self.update_subject_student)
        self.form_subject_view.btn_add_cancel.bind('<Button-1>', lambda event: self.form_subject_view.destroy())

        # Set value in form
        self.form_subject_view.title1.config(text='Sửa học phần')
        values = self.get_item_on_select_subject_view()[1:]
        print(values)
        # Semester
        self.form_subject_view.combo_semester.set(values[2])
        self.form_subject_view.combo_semester.config(state='disable')
        # Subject_id
        self.form_subject_view.combo_subject_id.set(values[0])
        # Subject_name
        self.form_subject_view.ent_subject_name.config(state='normal')
        self.form_subject_view.ent_subject_name.insert(0, values[1])
        self.form_subject_view.ent_subject_name.config(state='readonly')
        # Student_id
        self.form_subject_view.ent_student_id.config(state='normal')
        self.form_subject_view.ent_student_id.insert(0, self.subject_view.ent_id.get())
        self.form_subject_view.ent_student_id.config(state='readonly')
        # Student_name
        self.form_subject_view.ent_student_name.config(state='normal')
        self.form_subject_view.ent_student_name.insert(0, self.subject_view.ent_student_name.get())
        self.form_subject_view.ent_student_name.config(state='readonly')
        # Credit
        self.form_subject_view.ent_credit.config(state='normal')
        self.form_subject_view.ent_credit.insert(0, values[3])
        self.form_subject_view.ent_credit.config(state='readonly')
        # Score
        self.form_subject_view.ent_score_regular.insert(0, values[4])
        self.form_subject_view.ent_score_midterm.insert(0, values[5])
        self.form_subject_view.ent_score_final.insert(0, values[6])

    def on_select_student_view(self, event):
        import os  # nếu trên file chưa import thì đưa lên đầu file cũng được

        # Selection return list id of records selected
        if self.student_view.tree.selection():
            self.student_view.ent_id.config(state='normal')
            selected_item = self.student_view.tree.selection()[0]
            values = self.student_view.tree.item(selected_item, 'values')

            student_id = values[1]
            student = self.student_model.get_student_by_id(student_id)

            # ====== Gán dữ liệu vào form ======
            # Id
            self.student_view.ent_id.delete(0, tk.END)
            self.student_view.ent_id.insert(0, student[0])

            # Name
            self.student_view.ent_name.delete(0, tk.END)
            self.student_view.ent_name.insert(0, student[1])

            # Address
            self.student_view.ent_address.delete(0, tk.END)
            self.student_view.ent_address.insert(0, student[3])

            # CCCD
            self.student_view.ent_cccd.delete(0, tk.END)
            self.student_view.ent_cccd.insert(0, student[4])

            # Sdt
            self.student_view.ent_phone.delete(0, tk.END)
            self.student_view.ent_phone.insert(0, student[5])

            # Email
            self.student_view.ent_email.delete(0, tk.END)
            self.student_view.ent_email.insert(0, student[6])

            # Birth
            self.student_view.date_birth.set_date(student[2])

            # Gender
            self.student_view.combo_gender.set(student[7])

            # Department
            self.student_view.combo_department.set(student[12])

            # Major
            self.student_view.combo_major.set(student[10])

            # Class
            self.student_view.combo_class.set(student[11])

            # Gen
            self.student_view.combo_gen.set(student[8])

            # ====== ẢNH ======
            # Lấy đường dẫn ảnh trong DB
            img_path = student[9]
            # Lưu lại cho chức năng add/update
            self.image_path = img_path if img_path not in (None, "", "None") else None

            # Xóa hết ảnh cũ trên canvas
            self.student_view.canvas.delete("all")

            if self.image_path and os.path.exists(self.image_path):
                try:
                    image = Image.open(self.image_path)
                    # resize theo kích thước canvas (IMAGE_W, IMAGE_H)
                    resized_image = image.resize((IMAGE_W, IMAGE_H))
                    self.photo = ImageTk.PhotoImage(resized_image)

                    # Vẽ ảnh mới
                    self.student_view.canvas.create_image(
                        0, 0, anchor=tk.NW, image=self.photo
                    )
                    # Giữ reference để ảnh không bị GC
                    self.student_view.canvas.image = self.photo
                except Exception as e:
                    print("Lỗi load ảnh:", e)
                    self.student_view.canvas.create_text(
                        IMAGE_W // 2, IMAGE_H // 2,
                        text="Lỗi ảnh",
                        fill="gray"
                    )
            else:
                # Nếu không có ảnh => hiện chữ placeholder
                self.student_view.canvas.create_text(
                    IMAGE_W // 2, IMAGE_H // 2,
                    text="No image",
                    fill="gray"
                )

            # Trạng thái các nút
            self.student_view.student_btn_update.config(state='normal')
            self.student_view.student_btn_delete.config(state='normal')
            self.student_view.student_btn_add.config(state='disable')
            self.student_view.ent_id.config(state='readonly')
        else:
            self.student_view.student_btn_update.config(state='disable')
            self.student_view.student_btn_delete.config(state='disable')
            self.student_view.student_btn_add.config(state='normal')
            self.student_view.ent_id.config(state='normal')

    def get_item_on_select_subject_view(self):
        if self.subject_view.tree.selection():
            select_item = self.subject_view.tree.selection()[0]
            values = self.subject_view.tree.item(select_item, 'values')
            return values

    def set_value_by_subject_id(self, event):
        # Subject name
        # print(self.form_subject_view.subject_id.get())
        subject_name = self.student_model.get_subject_name_credit_by_id((self.form_subject_view.subject_id.get(),))[0][
            0]
        self.form_subject_view.ent_subject_name.config(state='normal')
        self.form_subject_view.ent_subject_name.delete(0, tk.END)
        self.form_subject_view.ent_subject_name.insert(0, subject_name)
        self.form_subject_view.ent_subject_name.config(state='readonly')

        # Subject credit
        subject_credit = \
        self.student_model.get_subject_name_credit_by_id((self.form_subject_view.subject_id.get(),))[0][1]
        self.form_subject_view.ent_credit.config(state='normal')
        self.form_subject_view.ent_credit.delete(0, tk.END)
        self.form_subject_view.ent_credit.insert(0, subject_credit)
        self.form_subject_view.ent_credit.config(state='readonly')

    def set_value_by_student_id(self, event):
        if self.student_model.get_student_name_by_id((self.form_subject_view.ent_student_id.get(),)):
            student_name = self.student_model.get_student_name_by_id((self.form_subject_view.ent_student_id.get(),))[0][
                0]
            print(student_name)
            self.form_subject_view.ent_student_name.config(state='normal')
            self.form_subject_view.ent_student_name.delete(0, tk.END)
            self.form_subject_view.ent_student_name.insert(0, student_name)
            self.form_subject_view.ent_student_name.config(state='readonly')
        else:
            messagebox.showwarning('Lỗi', 'Mã sinh viên không tồn tại')
            self.form_subject_view.ent_student_name.config(state='normal')
            self.form_subject_view.ent_student_name.delete(0, tk.END)
            self.form_subject_view.ent_student_name.insert(0, "Không tìm thấy")
            self.form_subject_view.ent_student_name.config(state='readonly')

    def on_select_student_view(self, event):
        import os  # nếu đã import rồi thì bỏ dòng này

        if self.student_view.tree.selection():
            self.student_view.ent_id.config(state='normal')
            selected_item = self.student_view.tree.selection()[0]
            values = self.student_view.tree.item(selected_item, 'values')
            student_id = values[1]

            student = self.student_model.get_student_by_id(student_id)

            # ====== Gán dữ liệu vào form ======
            self.student_view.ent_id.delete(0, tk.END)
            self.student_view.ent_id.insert(0, student[0])

            self.student_view.ent_name.delete(0, tk.END)
            self.student_view.ent_name.insert(0, student[1])

            self.student_view.ent_address.delete(0, tk.END)
            self.student_view.ent_address.insert(0, student[3])

            self.student_view.ent_cccd.delete(0, tk.END)
            self.student_view.ent_cccd.insert(0, student[4])

            self.student_view.ent_phone.delete(0, tk.END)
            self.student_view.ent_phone.insert(0, student[5])

            self.student_view.ent_email.delete(0, tk.END)
            self.student_view.ent_email.insert(0, student[6])

            self.student_view.date_birth.set_date(student[2])
            self.student_view.combo_gender.set(student[7])
            self.student_view.combo_department.set(student[12])
            self.student_view.combo_major.set(student[10])
            self.student_view.combo_class.set(student[11])
            self.student_view.combo_gen.set(student[8])

            # ====== ẢNH ======
            img_path = student[9]
            # lưu lại cho add/update
            self.image_path = img_path if img_path not in (None, "", "None") else None

            # Xóa ảnh cũ
            self.student_view.canvas.delete("all")

            if self.image_path and os.path.exists(self.image_path):
                try:
                    image = Image.open(self.image_path)
                    resized_image = image.resize((IMAGE_W, IMAGE_H))
                    self.photo = ImageTk.PhotoImage(resized_image)
                    self.student_view.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
                    self.student_view.canvas.image = self.photo
                except Exception as e:
                    print("Lỗi load ảnh:", e)
                    # nếu lỗi vẫn hiện No image
                    self.student_view.canvas.create_text(
                        IMAGE_W // 2, IMAGE_H // 2,
                        text="No image",
                        fill="gray"
                    )
            else:
                # Không có ảnh hoặc đường dẫn sai → No image
                self.student_view.canvas.create_text(
                    IMAGE_W // 2, IMAGE_H // 2,
                    text="No image",
                    fill="gray"
                )

            # Trạng thái nút
            self.student_view.student_btn_update.config(state='normal')
            self.student_view.student_btn_delete.config(state='normal')
            self.student_view.student_btn_add.config(state='disable')
            self.student_view.ent_id.config(state='readonly')
        else:
            self.student_view.student_btn_update.config(state='disable')
            self.student_view.student_btn_delete.config(state='disable')
            self.student_view.student_btn_add.config(state='normal')
            self.student_view.ent_id.config(state='normal')

    def on_select_image(self, event):
        self.image_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.jpg;*.jpeg;*.png;*.gif")]
        )
        if self.image_path:
            image = Image.open(self.image_path)
            resized_image = image.resize((IMAGE_W, IMAGE_H))
            self.photo = ImageTk.PhotoImage(resized_image)

            self.student_view.canvas.delete("all")
            self.student_view.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
            self.student_view.canvas.image = self.photo

    def delete_all_items_tree(self, parent):
        for item in parent.tree.get_children():
            parent.tree.delete(item)

    def get_all_students(self, event):
        self.delete_all_items_tree(self.student_view)
        students = self.student_model.get_all_students()
        # print(students)
        # print(students[0][3])
        # print(type(students[0][3]))

        # Format birth Y/D/M -> M/D/Y
        for i in range(len(students)):
            students[i] = list(students[i])
            for j in range(len(students[i])):
                if j == 3:
                    students[i][j] = self.format_birth(str(students[i][j]))
        # print(students)
        # Push value to Tree
        for i in range(len(students)):
            self.student_view.tree.insert('', tk.END, values=((i + 1,) + tuple(students[i])))

    def format_birth(self, old_birth):
        old_birth = old_birth.replace('/', '-')
        # print(old_birth)
        birth = old_birth.split('-')
        birth.reverse()
        new_birth = '/'.join(birth)
        # print(new_birth)
        return new_birth

    def get_subject_by_id_semester(self, event):
        # Delete items current in tree
        self.delete_all_items_tree(self.subject_view)

        # Get student_id & semester
        student_id = self.subject_view.ent_id.get()
        semester = self.subject_view.semester.get()

        # Get items from database
        subjects = self.student_model.get_subject_by_id_semester((student_id, semester))
        # print(self.student_model.get_student_name_by_id((student_id,)))

        # Check validation student_id
        if self.student_model.get_student_name_by_id((student_id,)):
            student_name = self.student_model.get_student_name_by_id((student_id,))[0][0]

            # Change state entry -> normal
            self.subject_view.ent_student_name.configure(state='normal')
            # Insert value
            self.subject_view.ent_student_name.delete(0, tk.END)
            self.subject_view.ent_student_name.insert(0, student_name)
            # Change state -> disable
            self.subject_view.ent_student_name.configure(state='disable')

            # Set values into tree
            for i in range(len(subjects)):
                self.subject_view.tree.insert('', tk.END, values=((i + 1,) + subjects[i]))
        else:
            messagebox.showwarning('Lỗi', 'Mã sinh viên không tồn tại')

    def add_student(self, event):
        new_student = []

        # 1) Validate form trước
        is_valid, msg = self.validate_student_form()
        if not is_valid:
            messagebox.showwarning("Lỗi", msg)
            return

        # 2) Lấy lại dữ liệu (đã đảm bảo hợp lệ)
        student_id = self.student_view.ent_id.get().strip()
        student_name = self.student_view.ent_name.get().strip()
        student_birth = self.student_view.date_birth.get().strip()
        student_address = self.student_view.ent_address.get().strip()
        student_cccd = self.student_view.ent_cccd.get().strip()
        student_phone = self.student_view.ent_phone.get().strip()
        student_email = self.student_view.ent_email.get().strip()
        student_gender = self.student_view.gender.get().strip()
        student_department = self.student_view.department.get().strip()
        student_major = self.student_view.major.get().strip()
        student_class = self.student_view.classs.get().strip()
        student_gen = self.student_view.gen.get().strip()

        # 3) Lấy id major / class
        id_major = self.student_model.get_id_by_name('Major', student_major)
        id_class = self.student_model.get_id_by_name('Class', student_class)

        if not id_major or not id_class:
            messagebox.showwarning("Lỗi", "Không tìm thấy mã Chuyên ngành / Lớp trong CSDL.")
            return

        # 4) Kiểm tra trùng mã SV
        check_exists_student = self.student_model.get_student_name_by_id((student_id,))
        if len(check_exists_student) != 0:
            messagebox.showwarning('Lỗi', 'Mã sinh viên đã tồn tại')
            return

        # 5) Kiểm tra trùng CCCD / Email
        check_exists_cccd = self.student_model.get_student_by_cccd((student_cccd,))
        check_exists_email = self.student_model.get_student_by_email((student_email,))

        if len(check_exists_cccd) != 0:
            messagebox.showwarning('Lỗi', 'CCCD đã tồn tại')
            return

        if len(check_exists_email) != 0:
            messagebox.showwarning('Lỗi', 'Email đã tồn tại')
            return

        # 6) Hỏi xác nhận
        ask_confirm = messagebox.askokcancel('Thêm sinh viên', 'Bạn có muốn thêm sinh viên ?')
        if not ask_confirm:
            return

        # 7) Xử lý đường dẫn ảnh (nếu chưa chọn ảnh thì cho rỗng)
        image_path = getattr(self, "image_path", "")
        if not image_path:
            # Nếu bạn muốn bắt buộc phải có ảnh thì có thể:
            # messagebox.showwarning("Lỗi", "Vui lòng chọn ảnh sinh viên.")
            # return
            image_path = ""  # hoặc giá trị default

        # 8) Tạo tuple new_student & insert DB
        new_student.extend([
            student_id,
            student_name,
            self.format_birth(student_birth),
            student_address,
            student_cccd,
            student_phone,
            student_email,
            student_gender,
            student_gen,
            image_path,
            id_class[0],
            id_major[0]
        ])

        self.student_model.add_student(tuple(new_student))
        messagebox.showinfo('Thêm thành công', 'Thêm thành công')

        # 9) Load lại danh sách
        self.get_all_students('<Button-1>')

    def update_student(self, event):
        student = []

        # 1) Validate dữ liệu form
        is_valid, msg = self.validate_student_form()
        if not is_valid:
            messagebox.showwarning("Lỗi", msg)
            return

        # 2) Lấy value trong form
        student_id = self.student_view.ent_id.get().strip()
        student_name = self.student_view.ent_name.get().strip()
        student_birth = self.student_view.date_birth.get().strip()
        student_address = self.student_view.ent_address.get().strip()
        student_cccd = self.student_view.ent_cccd.get().strip()
        student_phone = self.student_view.ent_phone.get().strip()
        student_email = self.student_view.ent_email.get().strip()
        student_gender = self.student_view.gender.get().strip()
        student_department = self.student_view.department.get().strip()
        student_major = self.student_view.major.get().strip()
        student_class = self.student_view.classs.get().strip()
        student_gen = self.student_view.gen.get().strip()

        # 3) Lấy id major / class
        id_major = self.student_model.get_id_by_name('Major', student_major)
        id_class = self.student_model.get_id_by_name('Class', student_class)

        if not id_major or not id_class:
            messagebox.showwarning("Lỗi", "Không tìm thấy mã Chuyên ngành / Lớp trong CSDL.")
            return

        # 4) Xử lý đường dẫn ảnh:
        #    - Nếu có chọn ảnh mới -> dùng self.image_path
        #    - Nếu không -> lấy lại ảnh cũ từ DB
        if hasattr(self, "image_path") and self.image_path:
            image_path = self.image_path
        else:
            try:
                old_student = self.student_model.get_student_by_id(student_id)
                # student[9] là student_image theo code của bạn
                image_path = old_student[9]
            except Exception:
                # nếu có lỗi thì để rỗng
                image_path = ""

        # 5) Hỏi xác nhận sửa
        ask_confirm = messagebox.askokcancel('Sửa sinh viên', 'Bạn có muốn sửa sinh viên ?')
        if not ask_confirm:
            return

        # 6) Tạo tuple để update
        student.extend([
            student_name,
            self.format_birth(student_birth),
            student_address,
            student_cccd,
            student_phone,
            student_email,
            student_gender,
            student_gen,
            image_path,
            id_class[0],
            id_major[0],
            student_id
        ])

        # 7) Update vào DB
        self.student_model.update_student(tuple(student))
        messagebox.showinfo('Sửa thành công', 'Sửa thành công')

        # 8) Load lại danh sách
        self.get_all_students('<Button-1>')

    def delete_student(self, event):
        student_id = self.student_view.ent_id.get()
        ask_confirm = messagebox.askokcancel('Xóa sinh viên', 'Bạn có muốn xóa sinh viên ?')
        if ask_confirm:
            self.student_model.delete_student((student_id,))
            messagebox.showinfo('Xóa thành công', 'Xóa thành công')
            self.get_all_students('<Button-1>')

    def add_subject_student(self, event):
        student_id = self.form_subject_view.ent_student_id.get()
        student_name = self.form_subject_view.ent_student_name.get()
        subject_id = self.form_subject_view.subject_id.get()
        semester = self.form_subject_view.semester.get()
        score_regular = self.form_subject_view.ent_score_regular.get()
        score_midterm = self.form_subject_view.ent_score_midterm.get()
        score_final = self.form_subject_view.ent_score_final.get()

        # Check exists student
        if student_name != 'Không tìm thấy':
            try:
                score_regular = float(score_regular)
                score_midterm = float(score_midterm)
                score_final = float(score_final)
                if score_regular >= 0 and score_regular <= 10 and score_midterm >= 0 and score_midterm <= 10 and score_final >= 0 and score_final <= 10:
                    new_subject_student = (subject_id, student_id, semester, score_regular, score_midterm, score_final)
                    print(new_subject_student)
                    if not self.student_model.get_subject_student(
                            (new_subject_student[0], new_subject_student[1], new_subject_student[2])):
                        self.student_model.add_subject_student(new_subject_student)
                        # Xóa hoàn toàn TopLevel
                        self.form_subject_view.destroy()
                        messagebox.showinfo('Thành công', 'Thêm thành công')
                        # self.get_subject_by_id_semester('<Button-1>')
                    else:
                        messagebox.showwarning('Lỗi', 'Thông tin đã tồn tại')
                else:
                    messagebox.showwarning('Lỗi', 'Điểm không hợp lệ')
            except:
                messagebox.showwarning('Lỗi', 'Điểm không hợp lệ')

        else:
            messagebox.showwarning('Lỗi', 'Mã sinh viên không tồn tại')

    def update_subject_student(self, event):
        student_id = self.form_subject_view.ent_student_id.get()
        subject_id = self.form_subject_view.subject_id.get()
        semester = self.form_subject_view.semester.get()
        score_regular = self.form_subject_view.ent_score_regular.get()
        score_midterm = self.form_subject_view.ent_score_midterm.get()
        score_final = self.form_subject_view.ent_score_final.get()

        update_ss = (score_regular, score_midterm, score_final, subject_id, student_id, semester)
        print(update_ss)
        try:
            score_regular = float(score_regular)
            score_midterm = float(score_midterm)
            score_final = float(score_final)
            if score_regular >= 0 and score_regular <= 10 and score_midterm >= 0 and score_midterm <= 10 and score_final >= 0 and score_final <= 10:
                self.student_model.update_subject_student(update_ss)
                messagebox.showinfo('Thành công', 'Sửa thành công')
                self.form_subject_view.destroy()
                self.get_subject_by_id_semester('<Button-1>')
            else:
                messagebox.showwarning('Lỗi', 'Điểm không hợp lệ')
        except:
            messagebox.showwarning('Lỗi', 'Điểm không hợp lệ')

    def delete_subject_student(self, event):
        student_id = self.subject_view.ent_id.get()
        values_item = self.get_item_on_select_subject_view()

        if not values_item:
            messagebox.showwarning("Lỗi", "Vui lòng chọn một học phần để xóa!")
            return

        # Hỏi xác nhận
        subject_id = values_item[1]
        subject_name = values_item[2]
        semester = values_item[3]

        msg = f"Bạn có chắc chắn muốn xóa học phần:\n" \
              f"- Mã học phần: {subject_id}\n" \
              f"- Tên học phần: {subject_name}\n" \
              f"- Học kì: {semester}\n" \
              f"của sinh viên {student_id} không?"

        ask_confirm = messagebox.askokcancel("Xóa học phần", msg)
        if not ask_confirm:
            return

        # Thực hiện xóa
        self.student_model.delete_subject_student((subject_id, student_id, semester))
        messagebox.showinfo('Thành công', 'Xóa thành công')
        self.get_subject_by_id_semester('<Button-1>')

    def export_file_student(self, event):
        data = []
        # Get data excel from treeview
        for item in self.student_view.tree.get_children():
            value_item = self.student_view.tree.item(item, 'values')
            data.append(value_item)

        # Set name columns
        columns_name = ['STT', 'Mã sinh viên', 'Họ và tên', 'Giới tính', 'Ngày sinh', 'Khóa', 'Chuyên ngành', 'Lớp',
                        'GPA','Xếp loại']

        # Save file dialog
        file_path = filedialog.asksaveasfilename(defaultextension='.xlsx',
                                                 filetypes=[("Excel files", "*.xlsx"), ("PDF files", "*.pdf"),
                                                            ("All files", "*.*")])

        if file_path:
            # Save file
            _, file_extension = os.path.splitext(file_path)

            if file_extension == '.xlsx':
                df = pd.DataFrame(data=data, columns=columns_name)
                df.to_excel(file_path, index=False)
                messagebox.showinfo('Thành công', 'Xuất EXCEL thành công')

            elif file_extension == '.pdf':
                pdf = FPDF()
                pdf.add_page()
                # Thêm font hỗ trợ Unicode
                pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
                pdf.set_font("DejaVu", size=10)
                pdf.cell(0, 10, txt="Danh Sách Sinh Viên", ln=True, align="C")
                pdf.ln(10)

                # Heading
                pdf.set_font("DejaVu", size=6)
                for heading in columns_name:
                    pdf.cell(22, 10, txt=str(heading), border=1, align='C')
                pdf.ln(10)

                # Body
                for row in data:
                    for cell_data in row:
                        pdf.cell(22, 10, str(cell_data), border=1, align='C')
                    pdf.ln(10)

                # Export
                pdf.output(file_path)
                messagebox.showinfo('Thành công', 'Xuất PDF thành công')
            else:
                messagebox.showwarning('Lỗi', 'Định dạng không phù hợp')

    def export_file_subject(self, event):
        data = []
        # Lấy dữ liệu hiện tại trong treeview
        for item in self.subject_view.tree.get_children():
            value_item = self.subject_view.tree.item(item, 'values')
            data.append(value_item)

        if not data:
            messagebox.showwarning("Lỗi", "Không có dữ liệu để xuất!")
            return

        # Thông tin sinh viên từ ô nhập
        student_id = self.subject_view.ent_id.get().strip()
        student_name = self.subject_view.ent_student_name.get().strip()

        # Tên cột dùng cho PDF (giữ nguyên như treeview)
        columns_name_pdf = [
            'STT', 'Mã học phần', 'Tên học phần', 'Học kì', 'Số tín chỉ',
            'Điểm thường xuyên', 'Điểm giữa kì', 'Điểm cuối kì',
            'Điểm trung bình', 'Xếp loại'
        ]

        # Tên cột dùng cho EXCEL (thêm thông tin sinh viên)
        columns_name_excel = [
            'STT', 'Mã sinh viên', 'Tên sinh viên',
            'Mã học phần', 'Tên học phần', 'Học kì', 'Số tín chỉ',
            'Điểm thường xuyên', 'Điểm giữa kì', 'Điểm cuối kì',
            'Điểm trung bình', 'Xếp loại'
        ]

        # Save file dialog
        file_path = filedialog.asksaveasfilename(
            defaultextension='.xlsx',
            filetypes=[("Excel files", "*.xlsx"), ("PDF files", "*.pdf"), ("All files", "*.*")]
        )

        if file_path:
            _, file_extension = os.path.splitext(file_path)

            # ===== EXCEL: thêm cột Mã SV + Tên SV =====
            if file_extension == '.xlsx':
                new_data = []
                for row in data:
                    # row: (stt, subject_id, subject_name, semester, credit,
                    #       score_regular, score_midterm, score_final, dtb, rating)
                    stt = row[0]
                    rest = row[1:]  # phần còn lại sau STT
                    new_row = (stt, student_id, student_name) + tuple(rest)
                    new_data.append(new_row)

                df = pd.DataFrame(data=new_data, columns=columns_name_excel)
                df.to_excel(file_path, index=False)
                messagebox.showinfo('Thành công', 'Xuất EXCEL thành công')

            # ===== PDF: giữ nguyên như trước =====
            elif file_extension == '.pdf':
                pdf = FPDF()
                pdf.add_page()
                pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
                pdf.set_font("DejaVu", size=10)
                pdf.cell(0, 10, txt="Danh Sách Học Phần", ln=True, align="C")
                pdf.ln(10)

                pdf.set_font("DejaVu", size=5)
                for heading in columns_name_pdf:
                    pdf.cell(21, 10, txt=str(heading), border=1, align='C')
                pdf.ln(10)

                for row in data:
                    for cell_data in row:
                        pdf.cell(21, 10, str(cell_data), border=1, align='C')
                    pdf.ln(10)

                pdf.output(file_path)
                messagebox.showinfo('Thành công', 'Xuất PDF thành công')

            else:
                messagebox.showwarning('Lỗi', 'Định dạng không phù hợp')

    def export_file_subject_pdf(self, event):
        data = []
        # Lấy dữ liệu hiện tại trong Treeview
        for item in self.subject_view.tree.get_children():
            value_item = self.subject_view.tree.item(item, 'values')
            data.append(value_item)

        if not data:
            messagebox.showwarning("Lỗi", "Không có dữ liệu để xuất!")
            return

        # Thông tin sinh viên
        student_id = self.subject_view.ent_id.get().strip()
        student_name = self.subject_view.ent_student_name.get().strip()

        # Tên cột giống Treeview
        columns_name = [
            'STT', 'Mã học phần', 'Tên học phần', 'Học kì', 'Số tín chỉ',
            'Điểm thường xuyên', 'Điểm giữa kì', 'Điểm cuối kì',
            'Điểm trung bình', 'Xếp loại'
        ]

        # Hộp thoại lưu file – chỉ PDF
        file_path = filedialog.asksaveasfilename(
            defaultextension='.pdf',
            filetypes=[("PDF files", "*.pdf")]
        )

        if file_path:
            pdf = FPDF()
            pdf.add_page()

            # Font Unicode
            pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)

            # Tiêu đề
            pdf.set_font("DejaVu", size=12)
            pdf.cell(0, 10, txt="Danh Sách Học Phần", ln=True, align="C")
            pdf.ln(4)

            # Dòng thông tin sinh viên
            pdf.set_font("DejaVu", size=9)
            info_line = f"Mã SV: {student_id}    Tên SV: {student_name}"
            pdf.cell(0, 7, txt=info_line, ln=True)
            pdf.ln(4)

            # Heading bảng
            pdf.set_font("DejaVu", size=6)
            page_width = pdf.w - 2 * pdf.l_margin
            col_width = page_width / len(columns_name)

            for heading in columns_name:
                pdf.cell(col_width, 8, txt=str(heading), border=1, align='C')
            pdf.ln(8)

            # Body
            for row in data:
                for cell_data in row:
                    pdf.cell(col_width, 8, str(cell_data), border=1, align='C')
                pdf.ln(8)

            # Xuất file
            pdf.output(file_path)
            messagebox.showinfo('Thành công', 'Xuất PDF thành công')

    def refresh_infor(self, event=None):
        # Xóa text trong các ô nhập
        self.student_view.ent_id.config(state="normal")
        self.student_view.ent_id.delete(0, tk.END)
        self.student_view.ent_name.delete(0, tk.END)
        self.student_view.ent_address.delete(0, tk.END)
        self.student_view.ent_cccd.delete(0, tk.END)
        self.student_view.ent_phone.delete(0, tk.END)
        self.student_view.ent_email.delete(0, tk.END)

        # Reset combobox / date
        self.student_view.combo_gender.current(0)
        self.student_view.combo_gen.current(0)
        # Nếu muốn reset department/major/class thì:
        # self.student_view.combo_department.current(0)
        # self.student_view.combo_major.current(0)
        # self.student_view.combo_class.current(0)

        # Reset ngày sinh về hôm nay (hoặc ngày mặc định)
        # from datetime import date
        # self.student_view.date_birth.set_date(date.today())

        # Xóa ảnh trên canvas
        self.student_view.canvas.delete("all")
        # Vẽ placeholder "No image"
        self.student_view.canvas.create_text(
            IMAGE_W // 2, IMAGE_H // 2,
            text="No image",
            fill="gray"
        )

        # Xóa đường dẫn ảnh đang chọn
        self.image_path = None

        # Reset trạng thái nút
        self.student_view.student_btn_update.config(state='disable')
        self.student_view.student_btn_delete.config(state='disable')
        self.student_view.student_btn_add.config(state='normal')

    def studentview_back_dashboard(self, event):
        self.show_admin_dashboard_view('<Button-1>')

    def subjectview_back_dashboard(self, event):
        self.show_admin_dashboard_view('<Button-1>')

    def dashboard_logout(self, event):
        self.show_login_view('<Button-1>')

    def sort_heading(self, tree, col, reverse):
        # Lấy dữ liệu từ treeview và giá trị cột col
        data = [(tree.set(item, col), item) for item in tree.get_children()]
        if len(data) != 0:
            # Sắp xếp
            data.sort(reverse=reverse)
            # Cập nhật thứ tự
            for index, (_, item) in enumerate(data):
                tree.move(item, '', index)
            # Cập nhật
            tree.heading(col, command=lambda: self.sort_heading(tree, col, not reverse))

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def compute_stats_multi_filter(self, gen, major, class_name):
        """
        Lọc sinh viên theo 3 tiêu chí:
        - gen  (Khóa)      -> so với cột generation (index 4)
        - major (Ngành)    -> so với cột major_name (index 5)
        - class_name (Lớp) -> so với cột class_name (index 6)

        Trả về:
        - stats: dict thống kê
        - filtered: danh sách sinh viên sau khi lọc
        """
        # Lấy toàn bộ sinh viên: (student_id, name, gender, birth, generation, major, class, gpa, rating)
        students = self.student_model.get_all_students()

        # Lọc theo điều kiện (ô nào rỗng thì bỏ qua)
        filtered = []
        for st in students:
            st_gen = st[4]
            st_major = st[5]
            st_class = st[6]

            if gen and st_gen != gen:
                continue
            if major and st_major != major:
                continue
            if class_name and st_class != class_name:
                continue

            filtered.append(st)

        # Nếu không có sinh viên nào
        if not filtered:
            stats = {
                "total_students": 0,
                "avg_gpa": 0.0,
                "count_xuatsac": 0,
                "count_gioi": 0,
                "count_kha": 0,
                "count_trungbinh": 0,
                "count_yeu": 0
            }
            return stats, []

        # Tính GPA trung bình và số lượng theo xếp loại
        total = len(filtered)
        gpas = []
        for st in filtered:
            gpa_val = st[7]  # cột gpa
            if gpa_val is None:
                gpa_val = 0
            gpas.append(float(gpa_val))

        avg_gpa = round(sum(gpas) / total, 2)

        # Đếm theo xếp loại (thang 4.0)
        xs = gioi = kha = tb = yeu = 0
        for g in gpas:
            if g >= 3.6:
                xs += 1
            elif g >= 3.2:
                gioi += 1
            elif g >= 2.5:
                kha += 1
            elif g >= 2.0:
                tb += 1
            else:
                yeu += 1

        stats = {
            "total_students": total,
            "avg_gpa": avg_gpa,
            "count_xuatsac": xs,
            "count_gioi": gioi,
            "count_kha": kha,
            "count_trungbinh": tb,
            "count_yeu": yeu
        }

        return stats, filtered

    def show_statistics_view(self, event):
        """Mở màn hình thống kê."""
        self.clear_frame()
        self.stats_view = StatisticsView(self.root)
        self.stats_view.grid(row=0, column=0, sticky="nsew")
        self.root.update_idletasks()

        # Gắn event
        self.stats_view.btn_calculate.bind("<Button-1>", self.calculate_statistics)
        self.stats_view.btn_export_excel.bind("<Button-1>", self.export_stats_excel)
        self.stats_view.btn_export_pdf.bind("<Button-1>", self.export_stats_pdf)
        self.stats_view.btn_back.bind("<Button-1>", self.statsview_back_dashboard)
        self.stats_view.btn_reset.bind("<Button-1>", self.reset_statistics_form)

        # Chuẩn bị biến lưu kết quả để export
        self.stats_data = None
        self.stats_filtered_students = []
        self.stats_scope = "school"
        self.stats_value = None

    def statsview_back_dashboard(self, event):
        self.show_admin_dashboard_view('<Button-1>')

    def calculate_statistics(self, event=None):
        """
        Đọc 3 ô Khóa / Ngành / Lớp trong form thống kê,
        lọc danh sách sinh viên tương ứng và đổ kết quả ra giao diện.
        Ô nào để trống thì bỏ qua điều kiện đó.
        """
        # Lấy giá trị từ 3 ô nhập
        gen = self.stats_view.ent_khoa.get().strip()  # Khóa
        major = self.stats_view.ent_nganh.get().strip()  # Ngành
        class_name = self.stats_view.ent_lop.get().strip()  # Lớp

        # Gọi hàm tính toán
        stats, filtered = self.compute_stats_multi_filter(gen, major, class_name)

        # Lưu lại để export
        self.stats_data = stats
        self.stats_filtered_students = filtered

        # Mô tả phạm vi (để dùng khi export nếu muốn)
        parts = []
        if gen:
            parts.append(f"Khóa {gen}")
        if major:
            parts.append(f"Ngành {major}")
        if class_name:
            parts.append(f"Lớp {class_name}")

        if not parts:
            desc = "Toàn trường"
        else:
            desc = ", ".join(parts)

        self.stats_scope = "multi"  # kiểu lọc tổng hợp
        self.stats_value = desc  # mô tả phạm vi

        # Cập nhật lên màn hình
        self.stats_view.lbl_total_students_value.config(text=str(stats["total_students"]))
        self.stats_view.lbl_avg_gpa_value.config(text=f"{stats['avg_gpa']:.2f}")
        self.stats_view.lbl_xuatsac_value.config(text=str(stats["count_xuatsac"]))
        self.stats_view.lbl_gioi_value.config(text=str(stats["count_gioi"]))
        self.stats_view.lbl_kha_value.config(text=str(stats["count_kha"]))
        self.stats_view.lbl_trungbinh_value.config(text=str(stats["count_trungbinh"]))
        self.stats_view.lbl_yeu_value.config(text=str(stats["count_yeu"]))

    def export_stats_excel(self, event):
        """Xuất danh sách sinh viên theo phạm vi lọc hiện tại ra Excel."""
        if not hasattr(self, "stats_filtered_students") or self.stats_filtered_students is None:
            messagebox.showwarning("Lỗi", "Vui lòng tính thống kê trước khi xuất Excel!")
            return

        data = self.stats_filtered_students
        if not data:
            messagebox.showwarning("Lỗi", "Không có dữ liệu để xuất!")
            return

        # Chuẩn bị dữ liệu
        columns_name = [
            "Mã sinh viên", "Họ và tên", "Giới tính", "Ngày sinh",
            "Khóa", "Chuyên ngành", "Lớp", "GPA", "Xếp loại"
        ]

        rows = []
        for row in data:
            # row: (student_id, student_name, gender, birth, generation, major_name, class_name, gpa, rating)
            student_id = row[0]
            name = row[1]
            gender = row[2]
            birth = row[3]
            generation = row[4]
            major = row[5]
            class_name = row[6]
            gpa = row[7]
            rating = row[8]
            rows.append([student_id, name, gender, birth, generation, major, class_name, gpa, rating])

        file_path = filedialog.asksaveasfilename(
            defaultextension='.xlsx',
            filetypes=[("Excel files", "*.xlsx")]
        )

        if file_path:
            df = pd.DataFrame(data=rows, columns=columns_name)
            df.to_excel(file_path, index=False)
            messagebox.showinfo("Thành công", "Xuất Excel thành công")

    def export_stats_pdf(self, event):
        """Xuất danh sách sinh viên theo phạm vi lọc hiện tại ra PDF."""
        if not hasattr(self, "stats_filtered_students") or self.stats_filtered_students is None:
            messagebox.showwarning("Lỗi", "Vui lòng tính thống kê trước khi xuất PDF!")
            return

        data = self.stats_filtered_students
        if not data:
            messagebox.showwarning("Lỗi", "Không có dữ liệu để xuất!")
            return

        columns_name = [
            "Mã sinh viên", "Họ và tên", "Giới tính", "Ngày sinh",
            "Khóa", "Chuyên ngành", "Lớp", "GPA", "Xếp loại"
        ]

        # Chuẩn bị data cho PDF
        rows = []
        for row in data:
            student_id = row[0]
            name = row[1]
            gender = row[2]
            birth = row[3]
            generation = row[4]
            major = row[5]
            class_name = row[6]
            gpa = row[7]
            rating = row[8]
            rows.append([student_id, name, gender, birth, generation, major, class_name, gpa, rating])

        file_path = filedialog.asksaveasfilename(
            defaultextension='.pdf',
            filetypes=[("PDF files", "*.pdf")]
        )

        if file_path:
            pdf = FPDF()
            pdf.add_page()

            # Font Unicode (đảm bảo file DejaVuSans.ttf nằm cùng folder)
            pdf.add_font("DejaVu", "", "DejaVuSans.ttf", uni=True)
            pdf.set_font("DejaVu", size=12)
            pdf.cell(0, 10, txt="Danh sách sinh viên (thống kê)", ln=True, align="C")
            pdf.ln(5)

            # In thông tin phạm vi
            pdf.set_font("DejaVu", size=9)
            scope_text = ""
            if self.stats_scope == "school":
                scope_text = "Phạm vi: Toàn trường"
            elif self.stats_scope == "generation":
                scope_text = f"Phạm vi: Khóa = {self.stats_value}"
            elif self.stats_scope == "major":
                scope_text = f"Phạm vi: Ngành = {self.stats_value}"
            elif self.stats_scope == "class":
                scope_text = f"Phạm vi: Lớp = {self.stats_value}"

            pdf.cell(0, 8, txt=scope_text, ln=True, align="L")
            pdf.ln(3)

            # In tổng quan
            if self.stats_data:
                s = self.stats_data
                pdf.cell(0, 6, txt=f"Tổng số sinh viên: {s['total_students']}", ln=True, align="L")
                pdf.cell(0, 6, txt=f"GPA trung bình: {s['avg_gpa']:.2f}", ln=True, align="L")
                pdf.cell(0, 6, txt=f"Xuất sắc: {s['count_xuatsac']} | Giỏi: {s['count_gioi']} | "
                                   f"Khá: {s['count_kha']} | Trung bình: {s['count_trungbinh']} | "
                                   f"Yếu: {s['count_yeu']}", ln=True, align="L")
                pdf.ln(5)

            # Bảng chi tiết
            pdf.set_font("DejaVu", size=7)
            page_width = pdf.w - 2 * pdf.l_margin
            col_width = page_width / len(columns_name)

            # Header
            for heading in columns_name:
                pdf.cell(col_width, 8, txt=str(heading), border=1, align='C')
            pdf.ln(8)

            # Body
            for row in rows:
                for cell_data in row:
                    pdf.cell(col_width, 7, str(cell_data), border=1, align='C')
                pdf.ln(7)

            pdf.output(file_path)
            messagebox.showinfo("Thành công", "Xuất PDF thành công")

    def reset_statistics_form(self, event=None):
        # Reset combobox phạm vi về mặc định
        self.stats_view.scope.set("Toàn trường")

        # Xóa nội dung các ô nhập
        self.stats_view.ent_khoa.delete(0, tk.END)
        self.stats_view.ent_nganh.delete(0, tk.END)
        self.stats_view.ent_lop.delete(0, tk.END)

        # Reset toàn bộ giá trị thống kê về 0
        self.stats_view.lbl_total_students_value.config(text="0")
        self.stats_view.lbl_avg_gpa_value.config(text="0.00")
        self.stats_view.lbl_xuatsac_value.config(text="0")
        self.stats_view.lbl_gioi_value.config(text="0")
        self.stats_view.lbl_kha_value.config(text="0")
        self.stats_view.lbl_trungbinh_value.config(text="0")
        self.stats_view.lbl_yeu_value.config(text="0")







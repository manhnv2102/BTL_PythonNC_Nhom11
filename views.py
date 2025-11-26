import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from tkcalendar import DateEntry

PRIMARY_BG = "#F5F7FB"
CARD_BG = "#EEEEEE"
ACCENT_BG = "#4F81BD"
TITLE_FONT = ("Segoe UI", 16, "bold")
SUBTITLE_FONT = ("Segoe UI", 12, "bold")
TEXT_FONT = ("Segoe UI", 10)
IMAGE_W = 100
IMAGE_H = 150


class LoginView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)   # không set bg để ảnh phủ hết
        self.bg_image = None           # ImageTk.PhotoImage hiện tại
        self.bg_original = None        # Ảnh gốc (PIL Image)
        self.create_widgets()

    def create_widgets(self):
        # Cho LoginView giãn full trong ô grid
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ===== LOAD ẢNH GỐC (chỉ load 1 lần) =====
        self.bg_original = Image.open("imgs/haui.png")  # đường dẫn ảnh của bạn

        # Label nền (ban đầu chưa set image)
        self.bg_label = tk.Label(self)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Bind sự kiện resize để cập nhật ảnh nền
        self.bind("<Configure>", self._on_resize)

        # ===== CARD ĐĂNG NHẬP Ở GIỮA =====
        self.card = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.card.place(relx=0.5, rely=0.5, anchor="center", width=420, height=360)

        # Layout cho card
        for i in range(5):
            self.card.grid_rowconfigure(i, weight=1)
        self.card.grid_columnconfigure(0, weight=1)
        self.card.grid_columnconfigure(1, weight=2)

        # Title
        title = tk.Label(
            self.card,
            text="ĐĂNG NHẬP",
            font=TITLE_FONT,
            bg=CARD_BG,
            fg="#333"
        )
        title.grid(row=0, column=0, columnspan=2, pady=(20, 10))

        # Username
        self.lb_us = tk.Label(self.card, text="Tên tài khoản:", anchor="w", bg=CARD_BG, font=TEXT_FONT)
        self.lb_us.grid(row=1, column=0, padx=15, pady=10, sticky="w")

        self.ent_us = tk.Entry(self.card, width=30, font=TEXT_FONT)
        self.ent_us.grid(row=1, column=1, padx=15, pady=10, sticky="ew")

        # Password
        self.lb_pw = tk.Label(self.card, text="Mật khẩu:", anchor="w", bg=CARD_BG, font=TEXT_FONT)
        self.lb_pw.grid(row=2, column=0, padx=15, pady=10, sticky="w")

        self.ent_pw = tk.Entry(self.card, width=30, show="*", font=TEXT_FONT)
        self.ent_pw.grid(row=2, column=1, padx=15, pady=10, sticky="ew")

        # Checkbox show password
        self.show_pw = tk.IntVar(value=0)
        self.checkbtn_showpw = tk.Checkbutton(
            self.card,
            text="Hiển thị mật khẩu",
            variable=self.show_pw,
            bg=CARD_BG,
            font=("Segoe UI", 9)
        )
        self.checkbtn_showpw.grid(row=3, column=1, pady=(0, 10), sticky="w", padx=15)

        # Login button
        self.btn_login = tk.Button(
            self.card,
            text="Đăng nhập",
            width=12,
            height=1,
            bg=ACCENT_BG,
            fg="white",
            activebackground="#3A5C8A",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_login.grid(row=4, column=0, columnspan=2, pady=(10, 20))

    def _on_resize(self, event):
        """Tự động resize ảnh nền theo kích thước frame."""
        if event.width <= 0 or event.height <= 0:
            return

        # Resize từ ảnh gốc theo kích thước mới
        img = self.bg_original.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(img)

        # Cập nhật cho label nền
        self.bg_label.config(image=self.bg_image)

class AdminDashboardView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)   # không set bg để ảnh phủ hết
        self.bg_original = None
        self.bg_image = None
        self.create_widgets()

    def create_widgets(self):
        from PIL import Image, ImageTk

        # Cho frame cha giãn full trong root
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # ===== ẢNH NỀN (GỐC) =====
        self.bg_original = Image.open("imgs/haui.png")   # sửa đường dẫn nếu cần

        # Label nền, ban đầu chưa set image
        self.bg_label = tk.Label(self)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Mỗi khi frame đổi kích thước thì resize ảnh
        self.bind("<Configure>", self._on_resize)

        # ===== CARD Ở GIỮA =====
        card = tk.Frame(self, bg="#FFFFFF", bd=1, relief="solid")
        card.place(relx=0.5, rely=0.5, anchor="center", width=380, height=380)

        # Layout card: 4 hàng (Welcome + 3 nút)
        for i in range(4):
            card.grid_rowconfigure(i, weight=1)
        card.grid_columnconfigure(0, weight=1)

        card_style = {
            "relief": "solid",
            "bd": 1,
            "width": 20,
            "height": 2
        }

        # Welcome trong card
        self.lbl_welcome = tk.Label(
            card,
            text="Welcome",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#333"
        )
        self.lbl_welcome.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="n")

        # Nút Sinh viên
        self.btn_students = tk.Button(
            card,
            text="🎓  Sinh viên",
            font=("Segoe UI", 12, "bold"),
            bg="#E7CBCB",
            activebackground="#D9B8B8",
            **card_style
        )
        self.btn_students.grid(row=1, column=0, padx=40, pady=10, sticky="ew")

        # Nút Kết quả học tập
        self.btn_result = tk.Button(
            card,
            text="📝  Kết quả học tập",
            font=("Segoe UI", 12, "bold"),
            bg="#92DFC8",
            activebackground="#7EC7B1",
            **card_style
        )
        self.btn_result.grid(row=2, column=0, padx=40, pady=10, sticky="ew")

        # Nút Đăng xuất
        self.btn_logout = tk.Button(
            card,
            text="🔓  Đăng xuất",
            font=("Segoe UI", 12, "bold"),
            bg="#C8EBF3",
            activebackground="#B1D6E1",
            **card_style
        )
        self.btn_logout.grid(row=3, column=0, padx=40, pady=(10, 20), sticky="ew")

    def _on_resize(self, event):
        """Resize ảnh nền theo kích thước hiện tại của AdminDashboardView."""
        if event.width <= 0 or event.height <= 0 or self.bg_original is None:
            return

        from PIL import ImageTk, Image

        # Resize từ ảnh gốc theo width/height mới
        resized = self.bg_original.resize((event.width, event.height), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(resized)
        self.bg_label.config(image=self.bg_image)

class StudentView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=PRIMARY_BG)
        self.create_widgets()

    def create_widgets(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=45)
        self.grid_columnconfigure(1, weight=2)
        self.grid_columnconfigure(2, weight=55)

        # LEFT PANEL – FORM
        self.frame1 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame1.grid(row=0, column=0, sticky="nsew", padx=(15, 5), pady=15)

        # cho frame1 tự co giãn theo chiều cao
        self.frame1.grid_columnconfigure(0, weight=1)
        self.frame1.grid_rowconfigure(0, weight=3)  # Thông tin cá nhân (cao nhất)
        self.frame1.grid_rowconfigure(1, weight=2)  # Thông tin học tập
        self.frame1.grid_rowconfigure(2, weight=1)  # Hàng button

        # BỎ 2 dòng dưới đi (đừng dùng nữa)
        # self.frame1.grid_propagate(False)
        # self.frame1.config(width=520, height=480)

        # RIGHT PANEL – SEARCH + TABLE
        self.frame2 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame2.grid(row=0, column=2, sticky="nsew", padx=(5, 15), pady=15)
        self.frame2.grid_rowconfigure(0, weight=1)
        self.frame2.grid_rowconfigure(1, weight=10)
        self.frame2.grid_columnconfigure(0, weight=1)

        # ===== frame1 subframes =====
        self.frame1_1 = tk.Frame(self.frame1, bg=CARD_BG)
        self.frame1_1.grid(row=0, column=0, sticky="nsew", padx=10, pady=(8, 4))

        self.frame1_2 = tk.Frame(self.frame1, bg=CARD_BG)
        self.frame1_2.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 4))

        self.frame1_3 = tk.Frame(self.frame1, bg=CARD_BG)
        self.frame1_3.grid(row=2, column=0, sticky="nsew", padx=10, pady=(0, 8))

        # -------- frame1_1: Thông tin cá nhân (ẢNH TRÁI – ENTRY PHẢI) --------

        # 3 cột: [Ảnh] | [Label] | [Entry]
        self.frame1_1.grid_columnconfigure(0, weight=1)  # ảnh
        self.frame1_1.grid_columnconfigure(1, weight=1)  # label
        self.frame1_1.grid_columnconfigure(2, weight=2)  # entry

        # Tiêu đề
        self.title1_1 = tk.Label(
            self.frame1_1,
            text="Thông tin cá nhân",
            font=SUBTITLE_FONT,
            bg=CARD_BG
        )
        self.title1_1.grid(row=0, column=0, columnspan=3, pady=(0, 10), sticky="w")

        # ===== ẢNH BÊN TRÁI =====
        # (nên khai báo IMAGE_W, IMAGE_H ở đầu file, ví dụ: IMAGE_W = 110, IMAGE_H = 160)
        img_frame = tk.Frame(self.frame1_1, bg=CARD_BG)
        img_frame.grid(row=1, column=0, rowspan=8, sticky="n", padx=(0, 15))

        self.canvas = tk.Canvas(
            img_frame,
            width=IMAGE_W,
            height=IMAGE_H,
            bg="#F0F0F0",
            bd=0,
            highlightthickness=1,
            relief="solid"
        )
        self.canvas.pack(pady=(0, 5))

        self.canvas.create_text(
            IMAGE_W // 2,
            IMAGE_H // 2,
            text="No image",
            fill="gray"
        )

        self.btn_select_image = tk.Button(
            img_frame,
            text="Chọn ảnh",
            font=TEXT_FONT,
            bg="#EEEEEE",
            relief="flat"
        )
        self.btn_select_image.pack(pady=(5, 0))

        # ===== CÁC TRƯỜNG THÔNG TIN BÊN PHẢI (XẾP DỌC) =====
        r = 1  # bắt đầu cùng hàng với ảnh

        # Mã sinh viên
        self.lbl_id = tk.Label(self.frame1_1, text="Mã sinh viên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_id.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_id = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_id.grid(row=r, column=2, padx=5, pady=4, sticky="ew")
        r += 1

        # Họ và tên
        self.lbl_name = tk.Label(self.frame1_1, text="Họ và tên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_name.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_name = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_name.grid(row=r, column=2, padx=5, pady=4, sticky="ew")
        r += 1

        # Email
        self.lbl_email = tk.Label(self.frame1_1, text="Email", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_email.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_email = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_email.grid(row=r, column=2, padx=5, pady=4, sticky="ew")
        r += 1

        # Giới tính
        self.lbl_gender = tk.Label(self.frame1_1, text="Giới tính", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_gender.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.gender = tk.StringVar()
        self.combo_gender = ttk.Combobox(
            self.frame1_1,
            textvariable=self.gender,
            state="readonly",
            font=TEXT_FONT,
            width=10
        )
        self.combo_gender["values"] = ["Nam", "Nữ", "Khác"]
        self.combo_gender.current(0)
        self.combo_gender.grid(row=r, column=2, padx=5, pady=4, sticky="w")
        r += 1

        # Ngày sinh
        self.lbl_birth = tk.Label(self.frame1_1, text="Ngày sinh", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_birth.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.date_birth = DateEntry(self.frame1_1, date_pattern="dd/mm/yyyy", font=TEXT_FONT, width=12)
        self.date_birth.grid(row=r, column=2, padx=5, pady=4, sticky="w")
        r += 1

        # Địa chỉ
        self.lbl_address = tk.Label(self.frame1_1, text="Địa chỉ", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_address.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_address = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_address.grid(row=r, column=2, padx=5, pady=4, sticky="ew")
        r += 1

        # CCCD
        self.lbl_cccd = tk.Label(self.frame1_1, text="CCCD", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_cccd.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_cccd = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_cccd.grid(row=r, column=2, padx=5, pady=4, sticky="ew")
        r += 1

        # Số điện thoại
        self.lbl_phone = tk.Label(self.frame1_1, text="Số điện thoại", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_phone.grid(row=r, column=1, padx=5, pady=4, sticky="w")
        self.ent_phone = tk.Entry(self.frame1_1, font=TEXT_FONT)
        self.ent_phone.grid(row=r, column=2, padx=5, pady=4, sticky="ew")

        # -------- frame1_2: Academic info (xếp dọc) --------

        # 2 cột: Label | Entry
        self.frame1_2.grid_columnconfigure(0, weight=1)
        self.frame1_2.grid_columnconfigure(1, weight=2)

        self.title1_2 = tk.Label(
            self.frame1_2,
            text="Thông tin học tập",
            bg=CARD_BG,
            font=SUBTITLE_FONT
        )
        self.title1_2.grid(row=0, column=0, columnspan=2, padx=5, pady=(0, 10), sticky="w")

        r = 1  # row counter bắt đầu dưới tiêu đề

        # Khoa
        self.lbl_department = tk.Label(self.frame1_2, text="Khoa", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_department.grid(row=r, column=0, padx=5, pady=4, sticky="w")
        self.department = tk.StringVar()
        self.combo_department = ttk.Combobox(self.frame1_2, textvariable=self.department, state="readonly",
                                             font=TEXT_FONT)
        self.combo_department.grid(row=r, column=1, padx=5, pady=4, sticky="ew")
        r += 1

        # Lớp
        self.lbl_class = tk.Label(self.frame1_2, text="Lớp", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_class.grid(row=r, column=0, padx=5, pady=4, sticky="w")
        self.classs = tk.StringVar()
        self.combo_class = ttk.Combobox(self.frame1_2, textvariable=self.classs, state="readonly", font=TEXT_FONT)
        self.combo_class.grid(row=r, column=1, padx=5, pady=4, sticky="ew")
        r += 1

        # Chuyên ngành
        self.lbl_major = tk.Label(self.frame1_2, text="Chuyên ngành", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_major.grid(row=r, column=0, padx=5, pady=4, sticky="w")
        self.major = tk.StringVar()
        self.combo_major = ttk.Combobox(self.frame1_2, textvariable=self.major, state="readonly", font=TEXT_FONT)
        self.combo_major.grid(row=r, column=1, padx=5, pady=4, sticky="ew")
        r += 1

        # Khóa
        self.lbl_gen = tk.Label(self.frame1_2, text="Khóa", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_gen.grid(row=r, column=0, padx=5, pady=4, sticky="w")
        self.gen = tk.StringVar()
        self.combo_gen = ttk.Combobox(self.frame1_2, textvariable=self.gen, state="readonly", font=TEXT_FONT)
        self.combo_gen["values"] = ["K14", "K15", "K16", "K17", "K18", "K19"]
        self.combo_gen.current(0)
        self.combo_gen.grid(row=r, column=1, padx=5, pady=4, sticky="ew")

        # -------- frame1_3: Buttons (tất cả trên 1 hàng) --------
        for i in range(5):  # 5 cột: Thêm, Sửa, Xóa, Làm mới, Quay lại
            self.frame1_3.grid_columnconfigure(i, weight=1)

        self.student_btn_add = tk.Button(
            self.frame1_3, text="Thêm", bg="#4CAF50", fg="white", relief="flat"
        )
        self.student_btn_add.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")

        self.student_btn_update = tk.Button(
            self.frame1_3, text="Sửa", bg="#FFB300", fg="black", relief="flat", state="disabled"
        )
        self.student_btn_update.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        self.student_btn_delete = tk.Button(
            self.frame1_3, text="Xóa", bg="#E53935", fg="black", relief="flat", state="disabled"
        )
        self.student_btn_delete.grid(row=0, column=2, padx=5, pady=5, sticky="nsew")

        self.student_btn_refresh = tk.Button(
            self.frame1_3, text="Làm mới", bg="#9E9E9E", fg="white", relief="flat"
        )
        self.student_btn_refresh.grid(row=0, column=3, padx=5, pady=5, sticky="nsew")

        self.student_btn_back = tk.Button(
            self.frame1_3, text="Quay lại", bg="#CCCCCC", relief="flat"
        )
        self.student_btn_back.grid(row=0, column=4, padx=5, pady=5, sticky="nsew")

        # ===== frame2_1: Search bar =====
        self.frame2_1 = tk.Frame(self.frame2, bg=CARD_BG)
        self.frame2_1.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        for i in range(7):  # thêm cột cho thoải mái
            self.frame2_1.grid_columnconfigure(i, weight=1)

        # ------- TÌM KIẾM -------
        self.lbl_find = tk.Label(self.frame2_1, text="Tìm kiếm theo", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_find.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.find = tk.StringVar()
        self.combo_find = ttk.Combobox(self.frame2_1, textvariable=self.find,
                                       state="readonly", font=TEXT_FONT)
        self.combo_find["values"] = ["Mã sinh viên", "Tên sinh viên",
                                     "Chuyên ngành", "Khóa", "Lớp", "Xếp loại"]
        self.combo_find.current(0)
        self.combo_find.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        # Ô nhập nội dung tìm kiếm ở CỘT KHÁC
        self.ent_find = tk.Entry(self.frame2_1, font=TEXT_FONT)
        self.ent_find.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        self.btn_find = tk.Button(self.frame2_1, text="Tìm kiếm",
                                  bg="#4F81BD", fg="white", relief="flat", font=TEXT_FONT)
        self.btn_find.grid(row=0, column=3, padx=5, pady=5, sticky="ew")

        self.btn_showall = tk.Button(self.frame2_1, text="Xem tất cả",
                                     bg="#6C757D", fg="white", relief="flat", font=TEXT_FONT)
        self.btn_showall.grid(row=0, column=4, padx=5, pady=5, sticky="ew")

        self.btn_export = tk.Button(self.frame2_1, text="Xuất Excel",
                                    bg="#2E7D32", fg="white", relief="flat", font=TEXT_FONT)
        self.btn_export.grid(row=0, column=5, padx=5, pady=5, sticky="ew")

        # ------- SẮP XẾP -------
        self.lbl_sort = tk.Label(self.frame2_1, text="Sắp xếp", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_sort.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.sort = tk.StringVar()
        self.combo_sort = ttk.Combobox(self.frame2_1, textvariable=self.sort,
                                       state="readonly", font=TEXT_FONT)
        self.combo_sort["values"] = ["Tên (A-Z)", "Tên (Z-A)",
                                     "GPA (Cao-thấp)", "GPA (Thấp-Cao)"]
        self.combo_sort.current(0)
        self.combo_sort.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        self.btn_sort = tk.Button(self.frame2_1, text="Sắp xếp",
                                  bg="#FFFF66", fg="black", relief="flat", font=TEXT_FONT)
        self.btn_sort.grid(row=1, column=2, padx=5, pady=5, sticky="ew")

        self.btn_reset = tk.Button(self.frame2_1, text="Làm mới",
                                  bg="#FFFFCC", fg="black", relief="flat", font=TEXT_FONT)
        self.btn_reset.grid(row=1, column=3, padx=5, pady=5, sticky="ew")

        self.btn_export_pdf = tk.Button(self.frame2_1, text="Xuất PDF",
                                    bg="#FFCCCC", fg="white", relief="flat", font=TEXT_FONT)
        self.btn_export_pdf.grid(row=1, column=4, padx=5, pady=5, sticky="ew")

        self.btn_stats = tk.Button(self.frame2_1, text="Thống kê",
                                        bg="#CCFF66", fg="black", relief="flat", font=TEXT_FONT)
        self.btn_stats.grid(row=1, column=5, padx=5, pady=5, sticky="ew")

        # ===== frame2_2: Treeview =====
        self.frame2_2 = tk.Frame(self.frame2, bg=CARD_BG)
        self.frame2_2.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.frame2_2.grid_columnconfigure(0, weight=1)
        self.frame2_2.grid_rowconfigure(0, weight=1)

        columns = ("stt", "student_id", "name", "gender", "birth", "generation", "major", "class", "gpa","rating")
        self.tree = ttk.Treeview(self.frame2_2, columns=columns, show="headings")
        self.tree.grid(row=0, column=0, sticky="nsew")

        headings = {
            "stt": "STT",
            "student_id": "Mã sinh viên",
            "name": "Họ và tên",
            "gender": "Giới tính",
            "birth": "Ngày sinh",
            "generation": "Khóa",
            "major": "Chuyên ngành",
            "class": "Lớp",
            "gpa": "GPA",
            "rating": "Xếp loại"
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, anchor="center", width=80, stretch=True)

        # Scrollbars
        self.scrollbar_x = ttk.Scrollbar(self.frame2_2, orient="horizontal", command=self.tree.xview)
        self.scrollbar_y = ttk.Scrollbar(self.frame2_2, orient="vertical", command=self.tree.yview)
        self.tree.configure(xscrollcommand=self.scrollbar_x.set, yscrollcommand=self.scrollbar_y.set)

        self.scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.scrollbar_y.grid(row=0, column=1, sticky="ns")

class SubjectView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=PRIMARY_BG)
        self.create_widgets()

    def create_widgets(self):
        self.grid_rowconfigure(0, weight=8)
        self.grid_rowconfigure(1, weight=12)
        self.grid_rowconfigure(2, weight=70)
        self.grid_rowconfigure(3, weight=10)
        self.grid_columnconfigure(0, weight=1)

        # Frame 1: Title
        self.frame1 = tk.Frame(self, bg=PRIMARY_BG)
        self.frame1.grid(row=0, column=0, sticky="nsew")
        self.frame1.grid_columnconfigure(0, weight=1)
        self.frame1.grid_rowconfigure(0, weight=1)

        self.title = tk.Label(
            self.frame1,
            text="Quản lý học phần",
            anchor="center",
            font=TITLE_FONT,
            bg=PRIMARY_BG
        )
        self.title.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        # Frame 2: Filter
        self.frame2 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame2.grid(row=1, column=0, sticky="nsew", padx=15, pady=(0, 10))

        # 7 cột: 0..6 (có thêm nút PDF)
        for i in range(7):
            self.frame2.grid_columnconfigure(i, weight=1)

        # Mã sinh viên
        self.lbl_student_id = tk.Label(self.frame2, text="Mã sinh viên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_student_id.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.ent_id = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_id.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        # Học kì
        self.lbl_semester = tk.Label(self.frame2, text="Học kì", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_semester.grid(row=0, column=2, padx=5, pady=5, sticky="w")

        self.semester = tk.StringVar()
        self.combo_semester = ttk.Combobox(
            self.frame2,
            textvariable=self.semester,
            state="readonly",
            font=TEXT_FONT
        )
        self.combo_semester["values"] = [
            "HK1", "HK2", "HK3", "HK4", "HK5",
            "HK6", "HK7", "HK8", "HK9", "HK10", "Tất cả"
        ]
        self.combo_semester.current(0)
        self.combo_semester.grid(row=0, column=3, padx=5, pady=5, sticky="ew")

        # Buttons
        self.btn_find = tk.Button(
            self.frame2,
            text="Tìm kiếm",
            bg="#4F81BD",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_find.grid(row=0, column=4, padx=5, pady=5, sticky="ew")

        self.btn_export = tk.Button(
            self.frame2,
            text="Xuất EXCEL",
            bg="#2E7D32",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_export.grid(row=0, column=5, padx=5, pady=5, sticky="ew")

        self.btn_export_pdf = tk.Button(
            self.frame2,
            text="Xuất PDF",
            bg="#FFCCCC",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_export_pdf.grid(row=0, column=6, padx=5, pady=5, sticky="ew")

        # Tên sinh viên
        self.lbl_student_name = tk.Label(self.frame2, text="Tên sinh viên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_student_name.grid(row=1, column=0, padx=5, pady=5, sticky="w")

        self.ent_student_name = tk.Entry(self.frame2, state="disabled", font=TEXT_FONT)
        self.ent_student_name.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        # Frame 3: Tree
        self.frame3 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame3.grid(row=2, column=0, sticky="nsew", padx=15, pady=(0, 10))
        self.frame3.grid_columnconfigure(0, weight=1)
        self.frame3.grid_rowconfigure(0, weight=1)

        columns = (
            "stt", "subject_id", "subject_name", "semester", "subject_credit",
            "score_regular", "score_midterm", "score_final", "score_avarage", "rating"
        )
        self.tree = ttk.Treeview(self.frame3, columns=columns, show="headings")
        self.tree.grid(row=0, column=0, sticky="nsew")

        headings = {
            "stt": "STT",
            "subject_id": "Mã học phần",
            "subject_name": "Tên học phần",
            "semester": "Học kì",
            "subject_credit": "Số tín chỉ",
            "score_regular": "Điểm thường xuyên",
            "score_midterm": "Điểm giữa kì",
            "score_final": "Điểm cuối kì",
            "score_avarage": "Điểm trung bình",
            "rating": "Xếp loại"
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, anchor="center", stretch=True, width=90)

        # Scrollbars
        scrollbar_y = ttk.Scrollbar(self.frame3, orient="vertical", command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(self.frame3, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        # Frame 4: buttons bottom
        self.frame4 = tk.Frame(self, bg=PRIMARY_BG)
        self.frame4.grid(row=3, column=0, sticky="nsew")

        # 4 cột cho 4 nút
        for i in range(4):
            self.frame4.grid_columnconfigure(i, weight=1)

        self.btn_add_subject = tk.Button(
            self.frame4,
            text="Thêm học phần",
            bg="#4CAF50",
            fg="white",
            relief="flat",
            width=25,
            height=2
        )
        self.btn_add_subject.grid(row=0, column=0, padx=10, pady=5)

        self.btn_update_subject = tk.Button(
            self.frame4,
            text="Sửa học phần",
            state="disabled",
            bg="#FFB300",
            fg="white",
            relief="flat",
            width=25,
            height=2
        )
        self.btn_update_subject.grid(row=0, column=1, padx=10, pady=5)

        self.btn_delete_subject = tk.Button(
            self.frame4,
            text="Xóa học phần",
            state="disabled",
            bg="#E53935",
            fg="white",
            relief="flat",
            width=25,
            height=2
        )
        self.btn_delete_subject.grid(row=0, column=2, padx=10, pady=5)

        self.btn_back = tk.Button(
            self.frame4,
            text="Quay lại",
            bg="#CCCCCC",
            relief="flat",
            width=25,
            height=2
        )
        self.btn_back.grid(row=0, column=3, padx=10, pady=5)

class TopLeveSubjectlView(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Form học phần")
        self.configure(bg=PRIMARY_BG)
        self.minsize(600, 350)
        self.create_widgets()

    def create_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=10)
        self.grid_rowconfigure(1, weight=80)
        self.grid_rowconfigure(2, weight=10)

        # Frame 1: Title
        self.frame1 = tk.Frame(self, bg=PRIMARY_BG)
        self.frame1.grid(row=0, column=0, sticky="nsew")
        self.frame1.grid_rowconfigure(0, weight=1)
        self.frame1.grid_columnconfigure(0, weight=1)

        self.title1 = tk.Label(self.frame1, text="Thêm học phần", font=TITLE_FONT, bg=PRIMARY_BG)
        self.title1.grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        # Frame 2: Form
        self.frame2 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame2.grid(row=1, column=0, sticky="nsew", padx=15, pady=5)

        for i in range(5):
            self.frame2.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.frame2.grid_columnconfigure(i, weight=1)

        # Student_id
        self.lbl_student_id = tk.Label(self.frame2, text="Mã sinh viên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_student_id.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.ent_student_id = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_student_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        # Student_name
        self.lbl_student_name = tk.Label(self.frame2, text="Tên sinh viên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_student_name.grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.ent_student_name = tk.Entry(self.frame2, state="disabled", font=TEXT_FONT)
        self.ent_student_name.grid(row=0, column=3, padx=5, pady=5, sticky="w")

        # Subject_id
        self.lbl_subject_id = tk.Label(self.frame2, text="Mã học phần", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_subject_id.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.subject_id = tk.StringVar()
        self.combo_subject_id = ttk.Combobox(self.frame2, state="readonly", textvariable=self.subject_id, font=TEXT_FONT)
        self.combo_subject_id.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        # Subject_name
        self.lbl_subject_name = tk.Label(self.frame2, text="Tên học phần", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_subject_name.grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.ent_subject_name = tk.Entry(self.frame2, state="readonly", width=25, font=TEXT_FONT)
        self.ent_subject_name.grid(row=1, column=3, padx=5, pady=5, sticky="w")

        # Semester
        self.lbl_semester = tk.Label(self.frame2, text="Học kì", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_semester.grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.semester = tk.StringVar()
        self.combo_semester = ttk.Combobox(self.frame2, state="readonly", textvariable=self.semester, font=TEXT_FONT)
        self.combo_semester["values"] = ["HK1", "HK2", "HK3", "HK4", "HK5", "HK6", "HK7", "HK8", "HK9", "HK10", "HK11", "HK12"]
        self.combo_semester.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        # Credit
        self.lbl_credit = tk.Label(self.frame2, text="Số tín chỉ", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_credit.grid(row=2, column=2, padx=5, pady=5, sticky="w")
        self.ent_credit = tk.Entry(self.frame2, state="readonly", font=TEXT_FONT)
        self.ent_credit.grid(row=2, column=3, padx=5, pady=5, sticky="w")

        # Score_regular
        self.lbl_score_regular = tk.Label(self.frame2, text="Điểm thường xuyên", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_score_regular.grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.ent_score_regular = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_score_regular.grid(row=3, column=1, padx=5, pady=5, sticky="w")

        # Score_midterm
        self.lbl_score_midterm = tk.Label(self.frame2, text="Điểm giữa kì", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_score_midterm.grid(row=3, column=2, padx=5, pady=5, sticky="w")
        self.ent_score_midterm = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_score_midterm.grid(row=3, column=3, padx=5, pady=5, sticky="w")

        # Score_final
        self.lbl_score_final = tk.Label(self.frame2, text="Điểm cuối kì", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_score_final.grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.ent_score_final = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_score_final.grid(row=4, column=1, padx=5, pady=5, sticky="w")

        # Frame 3: Buttons
        self.frame3 = tk.Frame(self, bg=PRIMARY_BG)
        self.frame3.grid(row=2, column=0, sticky="nsew")
        self.frame3.grid_columnconfigure(0, weight=1)
        self.frame3.grid_columnconfigure(1, weight=1)
        self.frame3.grid_rowconfigure(0, weight=1)

        self.btn_add_confirm = tk.Button(self.frame3, text="Xác nhận", bg="#4CAF50", fg="white", relief="flat", width=12)
        self.btn_add_confirm.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.btn_add_cancel = tk.Button(self.frame3, text="Hủy bỏ", bg="#E53935", fg="white", relief="flat", width=12)
        self.btn_add_cancel.grid(row=0, column=1, padx=10, pady=10, sticky="w")

class StatisticsView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=PRIMARY_BG)
        self.create_widgets()

    def create_widgets(self):
        # Layout tổng
        self.grid_rowconfigure(0, weight=10)   # title
        self.grid_rowconfigure(1, weight=20)   # bộ lọc
        self.grid_rowconfigure(2, weight=50)   # khu vực hiển thị kết quả
        self.grid_rowconfigure(3, weight=20)   # nút
        self.grid_columnconfigure(0, weight=1)

        # ===== Frame 1: Title =====
        self.frame1 = tk.Frame(self, bg=PRIMARY_BG)
        self.frame1.grid(row=0, column=0, sticky="nsew")
        self.frame1.grid_columnconfigure(0, weight=1)

        self.title = tk.Label(
            self.frame1,
            text="Thống kê sinh viên",
            font=TITLE_FONT,
            bg=PRIMARY_BG,
            anchor="center"
        )
        self.title.grid(row=0, column=0, padx=5, pady=10, sticky="ew")

        # ===== Frame 2: Bộ lọc =====
        self.frame2 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame2.grid(row=1, column=0, sticky="nsew", padx=15, pady=(0, 10))

        for i in range(6):
            self.frame2.grid_columnconfigure(i, weight=1)

        # Phạm vi
        lbl_scope = tk.Label(self.frame2, text="Phạm vi", bg=CARD_BG, font=TEXT_FONT)
        lbl_scope.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.scope = tk.StringVar()
        self.combo_scope = ttk.Combobox(
            self.frame2,
            textvariable=self.scope,
            state="readonly",
            font=TEXT_FONT
        )
        self.combo_scope["values"] = ["Toàn trường"]
        self.combo_scope.current(0)
        self.combo_scope.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        # Khóa
        self.lbl_khoa = tk.Label(self.frame2, text="Khóa", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_khoa.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.ent_khoa = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_khoa.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        # Ngành
        self.lbl_nganh = tk.Label(self.frame2, text="Ngành", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_nganh.grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.ent_nganh = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_nganh.grid(row=1, column=3, padx=5, pady=5, sticky="ew")

        # Lớp
        self.lbl_lop = tk.Label(self.frame2, text="Lớp", bg=CARD_BG, font=TEXT_FONT)
        self.lbl_lop.grid(row=1, column=4, padx=5, pady=5, sticky="w")
        self.ent_lop = tk.Entry(self.frame2, font=TEXT_FONT)
        self.ent_lop.grid(row=1, column=5, padx=5, pady=5, sticky="ew")

        # Nút tính thống kê
        self.btn_calculate = tk.Button(
            self.frame2,
            text="Tính thống kê",
            bg="#4F81BD",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_calculate.grid(row=2, column=0, columnspan=6, padx=5, pady=10, sticky="ew")

        # ===== Frame 3: Kết quả thống kê =====
        self.frame3 = tk.Frame(self, bg=CARD_BG, bd=1, relief="solid")
        self.frame3.grid(row=2, column=0, sticky="nsew", padx=15, pady=(0, 10))

        # 2 cột, căn giữa nội dung
        self.frame3.grid_columnconfigure(0, weight=1)
        self.frame3.grid_columnconfigure(1, weight=1)

        def make_row(row, text):
            """Tạo 1 dòng: label mô tả + label giá trị, đều căn giữa."""
            lbl = tk.Label(
                self.frame3, text=text, bg=CARD_BG,
                font=TEXT_FONT, anchor="center", justify="center"
            )
            lbl.grid(row=row, column=0, padx=10, pady=8, sticky="nsew")

            val = tk.Label(
                self.frame3, text="0", bg=CARD_BG,
                font=("Arial", 12, "bold"),
                fg="#2E7D32",
                anchor="center", justify="center"
            )
            val.grid(row=row, column=1, padx=10, pady=8, sticky="nsew")
            return val

        # GIỮ NGUYÊN TÊN BIẾN CŨ để controller không phải sửa
        self.lbl_total_students_value = make_row(0, "Tổng số sinh viên:")
        self.lbl_avg_gpa_value = make_row(1, "GPA trung bình:")
        self.lbl_xuatsac_value = make_row(2, "Số SV Xuất sắc:")
        self.lbl_gioi_value = make_row(3, "Số SV Giỏi:")
        self.lbl_kha_value = make_row(4, "Số SV Khá:")
        self.lbl_trungbinh_value = make_row(5, "Số SV Trung bình:")
        self.lbl_yeu_value = make_row(6, "Số SV Yếu:")

        # ===== FRAME 4: NÚT CUỐI =====
        self.frame_buttons = tk.Frame(self, bg=PRIMARY_BG)
        self.frame_buttons.grid(row=3, column=0, sticky="nsew", padx=15, pady=10)

        for i in range(4):
            self.frame_buttons.grid_columnconfigure(i, weight=1)

        # Xuất Excel
        self.btn_export_excel = tk.Button(
            self.frame_buttons,
            text="Xuất Excel",
            bg="#2E7D32",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_export_excel.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")

        # Xuất PDF
        self.btn_export_pdf = tk.Button(
            self.frame_buttons,
            text="Xuất PDF",
            bg="#1E88E5",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_export_pdf.grid(row=0, column=1, padx=10, pady=5, sticky="nsew")

        # Làm mới
        self.btn_reset = tk.Button(
            self.frame_buttons,
            text="Làm mới",
            bg="#9E9E9E",
            fg="white",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_reset.grid(row=0, column=2, padx=10, pady=5, sticky="nsew")

        # Quay lại
        self.btn_back = tk.Button(
            self.frame_buttons,
            text="Quay lại",
            bg="#BDBDBD",
            relief="flat",
            font=TEXT_FONT
        )
        self.btn_back.grid(row=0, column=3, padx=10, pady=5, sticky="nsew")









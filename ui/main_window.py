import sys
from pathlib import Path
from tkinter import Toplevel
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import ttk as tkttk
from tkinter import messagebox
import re

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from book import get_book_detail, search_book, delete_book, add_book, update_book
import reader
import borrow
import publisher
import category


class MainWindow:

    def __init__(self):

        self.root = ttk.Window(themename="flatly")

        self.root.title("图书管理系统")

        self.root.geometry("1200x700")

        self.root.resizable(False, False)

        self.current_view = "books"

        self.create_top()

        self.create_search()

        self.create_table()

        self.create_statusbar()

        self.show_books()

    
    # 顶部按钮
    
    def create_top(self):

        top = ttk.Frame(self.root)

        top.pack(fill=X, pady=10)

        ttk.Button(
            top,
            text="图书管理",
            bootstyle=PRIMARY,
            width=12,
            command=self.show_books
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            top,
            text="读者管理",
            bootstyle=SUCCESS,
            width=12,
            command=self.show_readers
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            top,
            text="借阅管理",
            bootstyle=INFO,
            width=12,
            command=self.show_borrows
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            top,
            text="出版社",
            bootstyle=WARNING,
            width=12,
            command=self.show_publishers
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            top,
            text="分类管理",
            bootstyle=SECONDARY,
            width=12,
            command=self.show_categories
        ).pack(side=LEFT, padx=5)

        ttk.Button(
            top,
            text="退出系统",
            bootstyle=DANGER,
            width=12,
            command=self.root.destroy
        ).pack(side=RIGHT, padx=10)

    
    # 查询区域
   
    def create_search(self):

        frame = ttk.LabelFrame(
            self.root,
            text="图书查询"
        )

        frame.pack(fill=X, padx=10)

        ttk.Label(
            frame,
            text="书名："
        ).pack(side=LEFT, padx=10)

        self.keyword = ttk.StringVar()

        ttk.Entry(
            frame,
            textvariable=self.keyword,
            width=30
        ).pack(side=LEFT)

        ttk.Button(
            frame,
            text="查询",
            bootstyle=SUCCESS,
            command=self.search_book
        ).pack(side=LEFT, padx=10)

        ttk.Button(
            frame,
            text="刷新",
            bootstyle=PRIMARY,
            command=self.load_books
        ).pack(side=LEFT)

        ttk.Button(
            frame,
            text="新增",
            bootstyle=INFO,
            command=self.add_book_window
        ).pack(side=RIGHT, padx=5)

        ttk.Button(
            frame,
            text="修改",
            bootstyle=WARNING,
            command=self.update_book_window
        ).pack(side=RIGHT, padx=5)

        ttk.Button(
            frame,
            text="删除",
            bootstyle=DANGER,
            command=self.delete_book
        ).pack(side=RIGHT, padx=5)

   
    # 数据表
  
    def create_table(self):

        self.table_frame = ttk.Frame(self.root)

        self.table_frame.pack(
            fill=BOTH,
            expand=True,
            padx=10,
            pady=10
        )

        columns = (
            "编号",
            "书名",
            "作者",
            "价格",
            "出版日期",
            "状态",
            "出版社",
            "分类"
        )

        widths = [
            80,
            220,
            120,
            80,
            120,
            80,
            120,
            120
        ]

        self.build_tree(columns, widths)

    def build_tree(self, columns, widths):

        for widget in self.table_frame.winfo_children():

            widget.destroy()

        self.tree = tkttk.Treeview(
            self.table_frame,
            columns=columns,
            show="headings",
            height=24
        )

        for col, width in zip(columns, widths):

            self.tree.heading(col, text=col)

            self.tree.column(
                col,
                width=width,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            self.table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side=LEFT,
            fill=BOTH,
            expand=True
        )

        scrollbar.pack(
            side=RIGHT,
            fill=Y

        )

    def show_books(self):

        self.current_view = "books"

        columns = (
            "编号",
            "书名",
            "作者",
            "价格",
            "出版日期",
            "状态",
            "出版社",
            "分类"
        )

        widths = [
            80,
            220,
            120,
            80,
            120,
            80,
            120,
            120
        ]

        self.build_tree(columns, widths)

        self.load_books()

    def show_readers(self):

        self.current_view = "readers"

        columns = (
            "编号",
            "姓名",
            "性别",
            "电话",
            "邮箱",
            "注册日期"
        )

        widths = [80, 140, 80, 120, 180, 120]

        self.build_tree(columns, widths)

        self.clear_table()

        rows = reader.get_all_readers()

        for row in rows:

            self.tree.insert("", END, values=tuple(row))

        self.update_status()

    def show_borrows(self):

        self.current_view = "borrows"

        columns = (
            "记录ID",
            "读者",
            "图书",
            "借阅日期",
            "归还日期",
            "管理员ID"
        )

        widths = [80, 140, 180, 120, 120, 100]

        self.build_tree(columns, widths)

        self.clear_table()

        rows = borrow.get_borrow_details()

        for row in rows:

            self.tree.insert("", END, values=tuple(row))

        self.update_status()

    def show_publishers(self):

        self.current_view = "publishers"

        columns = (
            "ID",
            "出版社",
            "地址",
            "电话"
        )

        widths = [80, 200, 260, 120]

        self.build_tree(columns, widths)

        self.clear_table()

        rows = publisher.get_all_publishers()

        for row in rows:

            self.tree.insert("", END, values=tuple(row))

        self.update_status()

    def show_categories(self):

        self.current_view = "categories"

        columns = (
            "ID",
            "分类名"
        )

        widths = [80, 220]

        self.build_tree(columns, widths)

        self.clear_table()

        rows = category.get_all_categories()

        for row in rows:

            self.tree.insert("", END, values=tuple(row))

        self.update_status()
            
    # 清空表格
    
    def clear_table(self):

        self.tree.delete(*self.tree.get_children())

    
    # 加载全部图书
    
    def load_books(self):

        self.clear_table()

        rows = get_book_detail()

        for row in rows:

            self.tree.insert(
                "",
                END,
                values=row
            )

    
    # 查询图书
    
    def search_book(self):

        keyword = self.keyword.get().strip()

        self.clear_table()

        if keyword == "":

            rows = get_book_detail()

        else:

            rows = search_book(keyword)

        for row in rows:

            self.tree.insert(
                "",
                END,
                values=tuple(row)
            )

    
    # 获取当前选中图书
    
    def get_selected_book(self):

        item = self.tree.focus()

        print(f"DEBUG: get_selected_book called, focus={item}")

        if item == "":

            messagebox.showwarning(
                "提示",
                "请先选择一本图书！"
            )

            return None

        values = self.tree.item(item, "values")

        return values

    def _extract_int(self, val):

        try:

            return int(val)

        except Exception:

            s = str(val)

            m = re.search(r"-?\d+", s)

            if m:

                return int(m.group(0))

            return None

    
    # 删除图书
    
    def delete_book(self):
        values = self.get_selected_book()

        if values is None:
            return

        view = self.current_view

        if view == "books":

            result = messagebox.askyesno("确认", f"确定删除《{values[1]}》？")

            if result:

                book_id = self._extract_int(values[0])

                if book_id is None:

                    messagebox.showwarning("提示", "无法识别图书 ID。")

                    return

                delete_book(book_id)

                messagebox.showinfo("成功", "删除成功！")

                self.load_books()

        elif view == "borrows":

            result = messagebox.askyesno("确认", f"确定删除借阅记录 ID={values[0]}？")

            if result:

                rid = self._extract_int(values[0])

                if rid is None:

                    messagebox.showwarning("提示", "无法识别借阅记录 ID。")

                    return

                borrow.delete_borrow_record(rid)

                messagebox.showinfo("成功", "删除成功！")

                self.show_borrows()

        elif view == "readers":

            result = messagebox.askyesno("确认", f"确定删除读者 ID={values[0]}？")

            if result:

                rid = self._extract_int(values[0])

                if rid is None:

                    messagebox.showwarning("提示", "无法识别读者 ID。")

                    return

                reader.delete_reader(rid)

                messagebox.showinfo("成功", "删除成功！")

                self.show_readers()

        elif view == "publishers":

            result = messagebox.askyesno("确认", f"确定删除出版社 ID={values[0]}？")

            if result:

                pid = self._extract_int(values[0])

                if pid is None:

                    messagebox.showwarning("提示", "无法识别出版社 ID。")

                    return

                publisher.delete_publisher(pid)

                messagebox.showinfo("成功", "删除成功！")

                self.show_publishers()

        elif view == "categories":

            result = messagebox.askyesno("确认", f"确定删除分类 ID={values[0]}？")

            if result:

                cid = self._extract_int(values[0])

                if cid is None:

                    messagebox.showwarning("提示", "无法识别分类 ID。")

                    return

                category.delete_category(cid)

                messagebox.showinfo("成功", "删除成功！")

                self.show_categories()

        else:

            messagebox.showwarning("提示", "当前视图不支持删除操作。")

    
            
    # 新增图书窗口
    
    def add_book_window(self):

        view = self.current_view

        # 新增图书
        if view == "books":

            win = Toplevel(self.root)

            win.title("新增图书")

            win.geometry("400x420")

            labels = [
                "书名",
                "作者",
                "价格",
                "出版日期",
                "状态",
                "出版社ID",
                "分类ID"
            ]

            entries = []

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=10, sticky=W)

                entry = ttk.Entry(win, width=25)

                entry.grid(row=i, column=1, padx=10)

                entries.append(entry)

            ttk.Button(win, text="保存", bootstyle=SUCCESS, command=lambda: self.save_book(win, entries)).grid(row=8, column=0, columnspan=2, pady=20)

        elif view == "readers":

            win = Toplevel(self.root)

            win.title("新增读者")

            win.geometry("420x320")

            labels = ["姓名", "性别", "电话", "邮箱", "注册日期"]

            entries = []

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存", bootstyle=SUCCESS, command=lambda: self.save_reader(win, entries)).grid(row=6, column=0, columnspan=2, pady=12)

        elif view == "publishers":

            win = Toplevel(self.root)

            win.title("新增出版社")

            win.geometry("420x260")

            labels = ["出版社", "地址", "电话"]

            entries = []

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存", bootstyle=SUCCESS, command=lambda: self.save_publisher(win, entries)).grid(row=4, column=0, columnspan=2, pady=12)

        elif view == "categories":

            win = Toplevel(self.root)

            win.title("新增分类")

            win.geometry("360x160")

            labels = ["分类名"]

            entries = []

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存", bootstyle=SUCCESS, command=lambda: self.save_category(win, entries)).grid(row=2, column=0, columnspan=2, pady=12)


        elif view == "borrows":

            win = Toplevel(self.root)

            win.title("新增借阅记录")

            win.geometry("420x260")

            labels = ["读者ID", "图书ID", "借阅日期", "归还日期", "管理员ID"]

            entries = []

            # 准备下拉数据
            readers = [(r[0], r[1]) for r in reader.get_all_readers()]
            # 使用 get_book_detail 获取可选项（BookID, BookName）
            books = [(b[0], b[1]) for b in get_book_detail()]

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                if i == 0:

                    cb = tkttk.Combobox(win, width=28, values=[f"{r[0]} - {r[1]}" for r in readers])

                    if readers:

                        cb.set(f"{readers[0][0]} - {readers[0][1]}")

                    cb.grid(row=i, column=1)

                    entries.append(cb)

                elif i == 1:

                    cb = tkttk.Combobox(win, width=28, values=[f"{b[0]} - {b[1]}" for b in books])

                    if books:

                        cb.set(f"{books[0][0]} - {books[0][1]}")

                    cb.grid(row=i, column=1)

                    entries.append(cb)

                else:

                    e = ttk.Entry(win, width=30)

                    e.grid(row=i, column=1)

                    entries.append(e)

            ttk.Button(win, text="保存", bootstyle=SUCCESS, command=lambda: self.save_borrow(win, entries)).grid(row=6, column=0, columnspan=2, pady=12)

        else:

            messagebox.showwarning("提示", "当前视图不支持新增操作。")

    
    # 保存图书
    
    def save_book(self,
                  win,
                  entries):

        values = [

            e.get().strip()

            for e in entries

        ]

        if "" in values:

            messagebox.showwarning(

                "提示",

                "请填写完整信息！"

            )

            return

        add_book(

            values[0],

            values[1],

            float(values[2]),

            values[3],

            values[4],

            int(values[5]),

            int(values[6])

        )

        messagebox.showinfo(

            "成功",

            "新增成功！"

        )

        win.destroy()

        self.load_books()

    
    # 修改窗口
    
    def update_book_window(self):

        print(f"DEBUG: update_book_window called, current_view={self.current_view}")

        values = self.get_selected_book()

        if values is None:

            return

        # 根据当前视图路由到不同的编辑窗口
        if self.current_view == "books":

            win = Toplevel(self.root)

            win.title("修改图书")

            win.geometry("400x420")

            labels = [

                "书名",

                "作者",

                "价格",

                "出版日期",

                "状态",

                "出版社ID",

                "分类ID"

            ]

            entries = []

            # values: ID, BookName, Author, PublisherName, CategoryName, Price, PublishDate, Status
            old = [

                values[1],

                values[2],

                values[5],

                values[6],

                values[7],

                values[3],

                values[4]

            ]

            for i in range(len(labels)):

                ttk.Label(

                    win,

                    text=labels[i]

                ).grid(

                    row=i,

                    column=0,

                    padx=15,

                    pady=10,

                    sticky=W

                )

                e = ttk.Entry(

                    win,

                    width=25

                )

                e.insert(

                    0,

                    old[i]

                )

                e.grid(

                    row=i,

                    column=1

                )

                entries.append(e)

            ttk.Button(

                win,

                text="保存修改",

                bootstyle=WARNING,

                command=lambda:
                self.update_book_data(
                    win,
                    values[0],
                    entries
                )

            ).grid(

                row=8,

                column=0,

                columnspan=2,

                pady=20

            )

        elif self.current_view == "borrows":

            # 编辑借阅记录，使用 borrow.get_record_by_id 获取原始 ID 字段
            record_id = values[0]
            parsed_id = self._extract_int(record_id)
            print(f"DEBUG: editing borrow record, raw={record_id}, parsed={parsed_id}")

            if parsed_id is None:

                messagebox.showwarning(

                    "提示",

                    "无法识别借阅记录 ID。"

                )

                return

            record = borrow.get_record_by_id(parsed_id)

            if record is None:

                messagebox.showwarning(

                    "提示",

                    "未能获取借阅记录详情。"

                )

                return

            win = Toplevel(self.root)

            win.title("修改借阅记录")

            win.geometry("420x320")

            labels = [
                "读者ID",
                "图书ID",
                "借阅日期",
                "归还日期",
                "管理员ID"
            ]

            entries = []

            # 准备下拉数据（ID, 名称）
            readers = [(r[0], r[1]) for r in reader.get_all_readers()]
            books = [(b[0], b[1]) for b in get_book_detail()]

            # record: (RecordID, ReaderID, BookID, BorrowDate, ReturnDate, AdminID)
            old = [
                record[1],
                record[2],
                record[3],
                record[4] if record[4] is not None else "",
                record[5]
            ]

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                if i == 0:

                    cb = tkttk.Combobox(win, width=28, values=[f"{r[0]} - {r[1]}" for r in readers])

                    if readers:

                        # 尝试设置为当前读者显示文本
                        display = f"{old[0]} - {dict(readers).get(old[0], readers[0][1])}"

                        cb.set(display)

                    cb.grid(row=i, column=1)

                    entries.append(cb)

                elif i == 1:

                    cb = tkttk.Combobox(win, width=28, values=[f"{b[0]} - {b[1]}" for b in books])

                    if books:

                        display = f"{old[1]} - {dict(books).get(old[1], books[0][1])}"

                        cb.set(display)

                    cb.grid(row=i, column=1)

                    entries.append(cb)

                else:

                    e = ttk.Entry(win, width=30)

                    e.insert(0, old[i])

                    e.grid(row=i, column=1)

                    entries.append(e)

            ttk.Button(
                win,
                text="保存修改",
                bootstyle=WARNING,
                command=lambda: self.update_borrow_data(win, parsed_id, entries)
            ).grid(row=6, column=0, columnspan=2, pady=16)

        elif self.current_view == "readers":

            rid = self._extract_int(values[0])

            if rid is None:

                messagebox.showwarning("提示", "无法识别读者 ID。")

                return

            rec = reader.get_reader_by_id(rid)

            if rec is None:

                messagebox.showwarning("提示", "未找到读者记录。")

                return

            win = Toplevel(self.root)

            win.title("修改读者")

            win.geometry("420x320")

            labels = ["姓名", "性别", "电话", "邮箱", "注册日期"]

            entries = []

            # rec: (ReaderID, ReaderName, Gender, Phone, Email, RegisterDate)
            old = [rec[1], rec[2], rec[3], rec[4], rec[5]]

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.insert(0, old[i])

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存修改", bootstyle=WARNING, command=lambda: self.update_reader_data(win, rid, entries)).grid(row=6, column=0, columnspan=2, pady=12)

        elif self.current_view == "publishers":

            pid = self._extract_int(values[0])

            if pid is None:

                messagebox.showwarning("提示", "无法识别出版社 ID。")

                return

            rec = publisher.get_publisher_by_id(pid)

            if rec is None:

                messagebox.showwarning("提示", "未找到出版社记录。")

                return

            win = Toplevel(self.root)

            win.title("修改出版社")

            win.geometry("420x260")

            labels = ["出版社", "地址", "电话"]

            entries = []

            # rec: (PublisherID, PublisherName, Address, Phone)
            old = [rec[1], rec[2], rec[3]]

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.insert(0, old[i])

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存修改", bootstyle=WARNING, command=lambda: self.update_publisher_data(win, pid, entries)).grid(row=4, column=0, columnspan=2, pady=12)

        elif self.current_view == "categories":

            cid = self._extract_int(values[0])

            if cid is None:

                messagebox.showwarning("提示", "无法识别分类 ID。")

                return

            rec = category.get_category_by_id(cid)

            if rec is None:

                messagebox.showwarning("提示", "未找到分类记录。")

                return

            win = Toplevel(self.root)

            win.title("修改分类")

            win.geometry("360x160")

            labels = ["分类名"]

            entries = []

            old = [rec[1]]

            for i, text in enumerate(labels):

                ttk.Label(win, text=text).grid(row=i, column=0, padx=15, pady=8, sticky=W)

                e = ttk.Entry(win, width=30)

                e.insert(0, old[i])

                e.grid(row=i, column=1)

                entries.append(e)

            ttk.Button(win, text="保存修改", bootstyle=WARNING, command=lambda: self.update_category_data(win, cid, entries)).grid(row=2, column=0, columnspan=2, pady=12)
        else:

            messagebox.showwarning(

                "提示",

                "当前视图不支持修改操作。"

            )

    
    # 更新数据库
    
    def update_book_data(self,
                         win,
                         book_id,
                         entries):

        values = [

            e.get().strip()

            for e in entries

        ]

        update_book(

            book_id,

            values[0],

            values[1],

            float(values[2]),

            values[3],

            values[4],

            int(values[5]),

            int(values[6])

        )

        messagebox.showinfo(

            "成功",

            "修改成功！"

        )

        win.destroy()

        self.load_books()

    
    # 更新借阅记录数据库
    
    def update_borrow_data(self,
                           win,
                           record_id,
                           entries):

        # 确保 record_id 为整数
        rid = self._extract_int(record_id)

        if rid is None:

            messagebox.showwarning(

                "提示",

                "无法识别借阅记录 ID，无法保存。"

            )

            return

        values = [

            e.get().strip()

            for e in entries

        ]

        # entries: ReaderID, BookID, BorrowDate, ReturnDate, AdminID
        reader_id = self._extract_int(values[0])
        book_id = self._extract_int(values[1])

        if reader_id is None or book_id is None:
            messagebox.showwarning(
                "提示",
                "无法识别读者ID或图书ID。"
            )
            return

        # 管理员ID 可选，尝试转换
        admin_id = None
        if values[4] != "":
            try:
                admin_id = int(values[4])
            except ValueError:
                admin_id = values[4]

        borrow_date = values[2]
        return_date = values[3] if values[3] != "" else None


        try:

            borrow.update_borrow_record(

                rid,

                reader_id,

                book_id,

                borrow_date,

                return_date,

                admin_id

            )

        except Exception as e:

            print("ERROR: update_borrow_record failed:", e)

            messagebox.showerror(

                "错误",

                f"保存失败：{e}"

            )

            return

        messagebox.showinfo(

            "成功",

            "修改成功！"

        )

        win.destroy()

        self.show_borrows()

    # ==========================
    # 保存/新增 操作 for readers/publishers/categories/borrows
    # ==========================
    def save_reader(self, win, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        reader.add_reader(values[0], values[1], values[2], values[3], values[4])

        messagebox.showinfo("成功", "新增成功！")

        win.destroy()

        self.show_readers()

    def save_publisher(self, win, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        publisher.add_publisher(values[0], values[1], values[2])

        messagebox.showinfo("成功", "新增成功！")

        win.destroy()

        self.show_publishers()

    def save_category(self, win, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        category.add_category(values[0])

        messagebox.showinfo("成功", "新增成功！")

        win.destroy()

        self.show_categories()

    def save_borrow(self, win, entries):

        values = [e.get().strip() for e in entries]

        reader_id = self._extract_int(values[0])
        book_id = self._extract_int(values[1])

        if reader_id is None or book_id is None:
            messagebox.showwarning("提示", "无法识别读者ID或图书ID。")
            return

        borrow_date = values[2]

        return_date = values[3] if values[3] != "" else None

        admin_id = None

        if values[4] != "":

            try:

                admin_id = int(values[4])

            except ValueError:

                admin_id = values[4]

        borrow.add_borrow_record(reader_id, book_id, borrow_date, return_date, admin_id)

        messagebox.showinfo("成功", "新增成功！")

        win.destroy()

        self.show_borrows()

    # ==========================
    # 更新读者/出版社/分类
    # ==========================
    def update_reader_data(self, win, reader_id, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        reader.update_reader(reader_id, values[0], values[1], values[2], values[3], values[4])

        messagebox.showinfo("成功", "修改成功！")

        win.destroy()

        self.show_readers()

    def update_publisher_data(self, win, publisher_id, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        publisher.update_publisher(publisher_id, values[0], values[1], values[2])

        messagebox.showinfo("成功", "修改成功！")

        win.destroy()

        self.show_publishers()

    def update_category_data(self, win, category_id, entries):

        values = [e.get().strip() for e in entries]

        if "" in values:

            messagebox.showwarning("提示", "请填写完整信息！")

            return

        category.update_category(category_id, values[0])

        messagebox.showinfo("成功", "修改成功！")

        win.destroy()

        self.show_categories()
            
    # 双击查看图书信息
    
    def show_book_info(self, event):

        item = self.tree.focus()

        if item == "":
            return

        values = self.tree.item(item, "values")

        info = f"""
图书编号：{values[0]}

书名：{values[1]}

作者：{values[2]}

出版社：{values[3]}

分类：{values[4]}

价格：{values[5]}

出版日期：{values[6]}

状态：{values[7]}
"""

        messagebox.showinfo(
            "图书信息",
            info
        )

    
    # 设置事件
    
    def bind_events(self):

        self.tree.bind(
            "<Double-1>",
            self.show_book_info
        )

    
    # 状态栏
    
    def create_statusbar(self):

        self.status = ttk.Label(
            self.root,
            text="欢迎使用图书管理系统",
            anchor=W
        )

        self.status.pack(
            side=BOTTOM,
            fill=X
        )
    
    
    # 更新状态栏
    
    def update_status(self):

        count = len(self.tree.get_children())

        self.status.config(
            text=f"当前共有 {count} 条图书记录"
        )

    
    # 重写load_books
    
    def load_books(self):

        self.clear_table()

        rows = get_book_detail()

        for row in rows:

            self.tree.insert(
                "",
                END,
                values=tuple(row)
            )

        self.update_status()

    
    # 运行
    
    def run(self):

        self.bind_events()

        self.root.mainloop()

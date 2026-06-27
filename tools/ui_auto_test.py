import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import types
import tkinter.messagebox as messagebox

# simple in-memory mocks
def make_mock_modules():
    book = types.ModuleType('book')
    reader = types.ModuleType('reader')
    publisher = types.ModuleType('publisher')
    category = types.ModuleType('category')
    borrow = types.ModuleType('borrow')

    # in-memory stores
    book._data = [
        (1, '书A', '作者A', '出版社A', '分类A', 10.0, '2026-01-01', '在架')
    ]
    reader._data = [
        (1, '张三', '男', '13800000000', 'a@b.com', '2026-01-01')
    ]
    publisher._data = [
        (1, '出版社A', '地址A', '010-00000000')
    ]
    category._data = [
        (1, '分类A')
    ]
    borrow._data = [
        (1, 1, 1, '2026-06-01', None, 1)  # RecordID, ReaderID, BookID, BorrowDate, ReturnDate, AdminID
    ]

    # book functions
    def get_book_detail():
        return [ (b[0], b[1], b[2], '出版社A', '分类A', b[5], b[6], b[7]) for b in book._data ]

    def delete_book(book_id):
        book._data = [b for b in book._data if b[0] != int(book_id)]

    def add_book(*args, **kwargs):
        nid = max([b[0] for b in book._data]) + 1 if book._data else 1
        book._data.append((nid, args[0], args[1], args[5], args[6], float(args[2]), args[3], args[4]))

    def update_book(book_id, *args):
        for i,b in enumerate(book._data):
            if b[0] == int(book_id):
                book._data[i] = (b[0], args[0], args[1], b[3], b[4], float(args[2]), args[3], args[4])

    book.get_book_detail = get_book_detail
    book.delete_book = delete_book
    book.add_book = add_book
    book.update_book = update_book
    def search_book(name):
        return [b for b in book.get_book_detail() if name in b[1]]

    book.search_book = search_book

    # reader functions
    def get_all_readers():
        return list(reader._data)

    def add_reader(name, gender, phone, email, regdate):
        nid = max([r[0] for r in reader._data]) + 1 if reader._data else 1
        reader._data.append((nid, name, gender, phone, email, regdate))

    def get_reader_by_id(rid):
        for r in reader._data:
            if r[0] == int(rid):
                return r
        return None

    def update_reader(rid, name, gender, phone, email, regdate):
        for i,r in enumerate(reader._data):
            if r[0] == int(rid):
                reader._data[i] = (r[0], name, gender, phone, email, regdate)

    def delete_reader(rid):
        reader._data = [r for r in reader._data if r[0] != int(rid)]

    reader.get_all_readers = get_all_readers
    reader.add_reader = add_reader
    reader.get_reader_by_id = get_reader_by_id
    reader.update_reader = update_reader
    reader.delete_reader = delete_reader

    # publisher
    def get_all_publishers():
        return list(publisher._data)

    def add_publisher(name, addr, phone):
        nid = max([p[0] for p in publisher._data]) + 1 if publisher._data else 1
        publisher._data.append((nid, name, addr, phone))

    def get_publisher_by_id(pid):
        for p in publisher._data:
            if p[0] == int(pid):
                return p
        return None

    def update_publisher(pid, name, addr, phone):
        for i,p in enumerate(publisher._data):
            if p[0] == int(pid):
                publisher._data[i] = (p[0], name, addr, phone)

    def delete_publisher(pid):
        publisher._data = [p for p in publisher._data if p[0] != int(pid)]

    publisher.get_all_publishers = get_all_publishers
    publisher.add_publisher = add_publisher
    publisher.get_publisher_by_id = get_publisher_by_id
    publisher.update_publisher = update_publisher
    publisher.delete_publisher = delete_publisher

    # category
    def get_all_categories():
        return list(category._data)

    def add_category(name):
        nid = max([c[0] for c in category._data]) + 1 if category._data else 1
        category._data.append((nid, name))

    def get_category_by_id(cid):
        for c in category._data:
            if c[0] == int(cid):
                return c
        return None

    def update_category(cid, name):
        for i,c in enumerate(category._data):
            if c[0] == int(cid):
                category._data[i] = (c[0], name)

    def delete_category(cid):
        category._data = [c for c in category._data if c[0] != int(cid)]

    category.get_all_categories = get_all_categories
    category.add_category = add_category
    category.get_category_by_id = get_category_by_id
    category.update_category = update_category
    category.delete_category = delete_category

    # borrow
    def get_borrow_details():
        out = []
        for r in borrow._data:
            rid, reader_id, book_id, bdate, rdate, admin = r
            # translate ids to names
            reader_name = None
            book_name = None
            for rr in reader._data:
                if rr[0] == reader_id:
                    reader_name = rr[1]
            for bb in book._data:
                if bb[0] == book_id:
                    book_name = bb[1]
            out.append((rid, reader_name, book_name, bdate, rdate, admin))
        return out

    def get_record_by_id(rid):
        for r in borrow._data:
            if r[0] == int(rid):
                return r
        return None

    def add_borrow_record(reader_id, book_id, borrow_date, return_date, admin_id):
        nid = max([b[0] for b in borrow._data]) + 1 if borrow._data else 1
        borrow._data.append((nid, int(reader_id), int(book_id), borrow_date, return_date, admin_id))

    def update_borrow_record(rid, reader_id, book_id, borrow_date, return_date, admin_id):
        for i,r in enumerate(borrow._data):
            if r[0] == int(rid):
                borrow._data[i] = (r[0], int(reader_id), int(book_id), borrow_date, return_date, admin_id)

    def delete_borrow_record(rid):
        borrow._data = [r for r in borrow._data if r[0] != int(rid)]

    borrow.get_borrow_details = get_borrow_details
    borrow.get_record_by_id = get_record_by_id
    borrow.add_borrow_record = add_borrow_record
    borrow.update_borrow_record = update_borrow_record
    borrow.delete_borrow_record = delete_borrow_record

    return {
        'book': book,
        'reader': reader,
        'publisher': publisher,
        'category': category,
        'borrow': borrow
    }


results = {}

try:
    # inject mocks before importing UI
    mocks = make_mock_modules()

    import sys as _sys
    for name, mod in mocks.items():
        _sys.modules[name] = mod

    import ui.main_window as mw

    # avoid blocking messageboxes
    messagebox.askyesno = lambda *a, **k: True
    messagebox.showinfo = lambda *a, **k: None
    messagebox.showwarning = lambda *a, **k: None
    messagebox.showerror = lambda *a, **k: None

    app = mw.MainWindow()

    views = [
        ("books", app.show_books, app.save_book, app.update_book_data),
        ("readers", app.show_readers, app.save_reader, app.update_reader_data),
        ("publishers", app.show_publishers, app.save_publisher, app.update_publisher_data),
        ("categories", app.show_categories, app.save_category, app.update_category_data),
        ("borrows", app.show_borrows, app.save_borrow, app.update_borrow_data),
    ]

    for name, show_fn, add_fn, update_fn in views:
        try:
            print('-- Testing view', name)
            show_fn()

            children = app.tree.get_children()
            if not children:
                # try add
                try:
                    print('Adding sample for', name)
                    if name == 'books':
                        app.save_book(type('W', (), {'destroy': lambda *a, **k: None}), [type('E', (), {'get': (lambda v: (lambda self, v=v: v))('TB')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('A')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('9.9')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('2026-01-01')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('在架')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('1')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('1')})()])
                    elif name == 'readers':
                        app.save_reader(type('W', (), {'destroy': lambda *a, **k: None}), [type('E', (), {'get': (lambda v: (lambda self, v=v: v))('测试读者')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('男')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('138')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('e@x')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('2026-01-01')})()])
                    elif name == 'publishers':
                        app.save_publisher(type('W', (), {'destroy': lambda *a, **k: None}), [type('E', (), {'get': (lambda v: (lambda self, v=v: v))('P')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('Addr')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('010')})()])
                    elif name == 'categories':
                        app.save_category(type('W', (), {'destroy': lambda *a, **k: None}), [type('E', (), {'get': (lambda v: (lambda self, v=v: v))('C')})()])
                    elif name == 'borrows':
                        app.save_borrow(type('W', (), {'destroy': lambda *a, **k: None}), [type('E', (), {'get': (lambda v: (lambda self, v=v: v))('1')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('1')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('2026-06-01')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('')})(), type('E', (), {'get': (lambda v: (lambda self, v=v: v))('1')})()])
                except Exception as e:
                    print('ADD_ERR', e)

                show_fn()
                children = app.tree.get_children()

            if not children:
                results[name] = 'NO_ROWS'
                continue

            # select first
            item = children[0]
            app.tree.selection_set(item)
            app.tree.focus(item)

            # 先执行更新，再执行删除
            try:
                # call update with same values
                if name == 'books':
                    vals = app.tree.item(item, 'values')
                    entries = []
                    # use publisher/category IDs as '1' in mock
                    for v in [vals[1], vals[2], vals[5], vals[6], vals[7], '1', '1']:
                        entries.append(type('E', (), {'get': (lambda x: (lambda self, x=x: x))(v)})())
                    app.update_book_data(type('W', (), {'destroy': lambda *a, **k: None}), vals[0], entries)
                elif name == 'readers':
                    vals = app.tree.item(item, 'values')
                    entries = [type('E', (), {'get': (lambda x: (lambda self, x=x: x))(v)})() for v in [vals[1], vals[2], vals[3], vals[4], vals[5]]]
                    app.update_reader_data(type('W', (), {'destroy': lambda *a, **k: None}), app._extract_int(vals[0]), entries)
                elif name == 'publishers':
                    vals = app.tree.item(item, 'values')
                    entries = [type('E', (), {'get': (lambda x: (lambda self, x=x: x))(v)})() for v in [vals[1], vals[2], vals[3]]]
                    app.update_publisher_data(type('W', (), {'destroy': lambda *a, **k: None}), app._extract_int(vals[0]), entries)
                elif name == 'categories':
                    vals = app.tree.item(item, 'values')
                    entries = [type('E', (), {'get': (lambda x: (lambda self, x=x: x))(vals[1])})()]
                    app.update_category_data(type('W', (), {'destroy': lambda *a, **k: None}), app._extract_int(vals[0]), entries)
                elif name == 'borrows':
                    vals = app.tree.item(item, 'values')
                    rid = app._extract_int(vals[0])
                    rec = __import__('borrow').get_record_by_id(rid)
                    entries = [type('E', (), {'get': (lambda x: (lambda self, x=x: x))(str(v))})() for v in [rec[1], rec[2], rec[3], rec[4] if rec[4] else '', rec[5]]]
                    app.update_borrow_data(type('W', (), {'destroy': lambda *a, **k: None}), rid, entries)

                results[name+'_update'] = 'OK'
            except Exception as e:
                results[name+'_update'] = f'ERR_UPDATE: {e}'

            # 再执行删除
            try:
                app.delete_book()
                results[name+'_delete'] = 'OK'
            except Exception as e:
                results[name+'_delete'] = f'ERR_DELETE: {e}'

            # 重新加载以验证删除
            show_fn()
            children = app.tree.get_children()

        except Exception as e:
            results[name] = f'ERR_VIEW: {e}'

finally:
    print('\n=== TEST RESULTS ===')
    for k, v in results.items():
        print(k, v)

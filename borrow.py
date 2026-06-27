from db import conn, cursor



# 查询全部借阅记录

def get_all_borrow_records():

    sql = """
    SELECT
        RecordID,
        ReaderID,
        BookID,
        BorrowDate,
        ReturnDate,
        AdminID
    FROM BorrowRecord
    ORDER BY RecordID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 根据记录编号查询

def get_record_by_id(record_id):

    sql = """
    SELECT *
    FROM BorrowRecord
    WHERE RecordID=?
    """

    cursor.execute(sql, (record_id,))

    return cursor.fetchone()



# 根据读者查询

def get_reader_records(reader_id):

    sql = """
    SELECT *
    FROM BorrowRecord
    WHERE ReaderID=?
    ORDER BY BorrowDate DESC
    """

    cursor.execute(sql, (reader_id,))

    return cursor.fetchall()



# 根据图书查询

def get_book_records(book_id):

    sql = """
    SELECT *
    FROM BorrowRecord
    WHERE BookID=?
    ORDER BY BorrowDate DESC
    """

    cursor.execute(sql, (book_id,))

    return cursor.fetchall()



# 当前未归还图书

def get_unreturned_books():

    sql = """
    SELECT *
    FROM BorrowRecord
    WHERE ReturnDate IS NULL
    ORDER BY BorrowDate
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 添加借阅记录

def add_borrow_record(reader_id,
                      book_id,
                      borrow_date,
                      return_date,
                      admin_id):

    sql = """
    INSERT INTO BorrowRecord
    (
        ReaderID,
        BookID,
        BorrowDate,
        ReturnDate,
        AdminID
    )
    VALUES
    (
        ?,?,?,?,?
    )
    """

    cursor.execute(sql,
                   (
                       reader_id,
                       book_id,
                       borrow_date,
                       return_date,
                       admin_id
                   ))

    conn.commit()



# 修改借阅记录

def update_borrow_record(record_id,
                         reader_id,
                         book_id,
                         borrow_date,
                         return_date,
                         admin_id):

    sql = """
    UPDATE BorrowRecord
    SET
        ReaderID=?,
        BookID=?,
        BorrowDate=?,
        ReturnDate=?,
        AdminID=?
    WHERE RecordID=?
    """

    cursor.execute(sql,
                   (
                       reader_id,
                       book_id,
                       borrow_date,
                       return_date,
                       admin_id,
                       record_id
                   ))

    conn.commit()



# 图书归还

def return_book(record_id,
                return_date):

    sql = """
    UPDATE BorrowRecord
    SET ReturnDate=?
    WHERE RecordID=?
    """

    cursor.execute(sql,
                   (
                       return_date,
                       record_id
                   ))

    conn.commit()



# 删除借阅记录

def delete_borrow_record(record_id):

    sql = """
    DELETE
    FROM BorrowRecord
    WHERE RecordID=?
    """

    cursor.execute(sql, (record_id,))

    conn.commit()



# 借阅记录数量

def count_records():

    sql = """
    SELECT COUNT(*)
    FROM BorrowRecord
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 查询完整借阅信息（三表连接）

def get_borrow_details():

    sql = """
    SELECT
        br.RecordID,
        r.ReaderName,
        b.BookName,
        br.BorrowDate,
        br.ReturnDate,
        br.AdminID
    FROM BorrowRecord br
    INNER JOIN Reader r
        ON br.ReaderID=r.ReaderID
    INNER JOIN Book b
        ON br.BookID=b.BookID
    ORDER BY br.RecordID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询未归还图书详情

def get_unreturned_details():

    sql = """
    SELECT
        br.RecordID,
        r.ReaderName,
        b.BookName,
        br.BorrowDate
    FROM BorrowRecord br
    INNER JOIN Reader r
        ON br.ReaderID=r.ReaderID
    INNER JOIN Book b
        ON br.BookID=b.BookID
    WHERE br.ReturnDate IS NULL
    ORDER BY br.BorrowDate
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询指定管理员办理记录

def get_admin_records(admin_id):

    sql = """
    SELECT *
    FROM BorrowRecord
    WHERE AdminID=?
    ORDER BY BorrowDate DESC
    """

    cursor.execute(sql, (admin_id,))

    return cursor.fetchall()



# 查询借阅次数最多的读者

def top_reader():

    sql = """
    SELECT
        ReaderID,
        COUNT(*) AS BorrowCount
    FROM BorrowRecord
    GROUP BY ReaderID
    ORDER BY BorrowCount DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询借阅次数最多的图书

def top_book():

    sql = """
    SELECT
        BookID,
        COUNT(*) AS BorrowCount
    FROM BorrowRecord
    GROUP BY BookID
    ORDER BY BorrowCount DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()
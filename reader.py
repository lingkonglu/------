from db import conn, cursor



# 查询全部读者

def get_all_readers():

    sql = """
    SELECT
        ReaderID,
        ReaderName,
        Gender,
        Phone,
        Email,
        RegisterDate
    FROM Reader
    ORDER BY ReaderID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 根据编号查询读者

def get_reader_by_id(reader_id):

    sql = """
    SELECT *
    FROM Reader
    WHERE ReaderID = ?
    """

    cursor.execute(sql, (reader_id,))

    return cursor.fetchone()



# 根据姓名模糊查询

def search_reader(reader_name):

    sql = """
    SELECT *
    FROM Reader
    WHERE ReaderName LIKE ?
    ORDER BY ReaderID
    """

    cursor.execute(sql, (f"%{reader_name}%",))

    return cursor.fetchall()



# 根据性别查询

def search_gender(gender):

    sql = """
    SELECT *
    FROM Reader
    WHERE Gender = ?
    ORDER BY ReaderID
    """

    cursor.execute(sql, (gender,))

    return cursor.fetchall()



# 根据手机号查询

def search_phone(phone):

    sql = """
    SELECT *
    FROM Reader
    WHERE Phone LIKE ?
    ORDER BY ReaderID
    """

    cursor.execute(sql, (f"%{phone}%",))

    return cursor.fetchall()



# 根据邮箱查询

def search_email(email):

    sql = """
    SELECT *
    FROM Reader
    WHERE Email LIKE ?
    ORDER BY ReaderID
    """

    cursor.execute(sql, (f"%{email}%",))

    return cursor.fetchall()



# 添加读者

def add_reader(reader_name,
               gender,
               phone,
               email,
               register_date):

    sql = """
    INSERT INTO Reader
    (
        ReaderName,
        Gender,
        Phone,
        Email,
        RegisterDate
    )
    VALUES
    (
        ?,?,?,?,?
    )
    """

    cursor.execute(sql,
                   (
                       reader_name,
                       gender,
                       phone,
                       email,
                       register_date
                   ))

    conn.commit()



# 修改读者

def update_reader(reader_id,
                  reader_name,
                  gender,
                  phone,
                  email,
                  register_date):

    sql = """
    UPDATE Reader
    SET
        ReaderName=?,
        Gender=?,
        Phone=?,
        Email=?,
        RegisterDate=?
    WHERE ReaderID=?
    """

    cursor.execute(sql,
                   (
                       reader_name,
                       gender,
                       phone,
                       email,
                       register_date,
                       reader_id
                   ))

    conn.commit()



# 删除读者

def delete_reader(reader_id):

    sql = """
    DELETE
    FROM Reader
    WHERE ReaderID = ?
    """

    cursor.execute(sql, (reader_id,))

    conn.commit()



# 查询读者数量

def count_readers():

    sql = """
    SELECT COUNT(*)
    FROM Reader
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 查询注册时间排序

def get_reader_by_register():

    sql = """
    SELECT *
    FROM Reader
    ORDER BY RegisterDate DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询借阅中的读者（连接查询）

def get_reader_with_borrow():

    sql = """
    SELECT
        r.ReaderID,
        r.ReaderName,
        r.Phone,
        b.BookID,
        b.BorrowDate,
        b.ReturnDate
    FROM Reader r
    INNER JOIN BorrowRecord b
        ON r.ReaderID = b.ReaderID
    ORDER BY r.ReaderID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询读者借阅数量（GROUP BY）

def reader_borrow_count():

    sql = """
    SELECT
        r.ReaderID,
        r.ReaderName,
        COUNT(b.RecordID) AS BorrowCount
    FROM Reader r
    LEFT JOIN BorrowRecord b
        ON r.ReaderID = b.ReaderID
    GROUP BY
        r.ReaderID,
        r.ReaderName
    ORDER BY BorrowCount DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 从未借过书的读者（嵌套查询）

def never_borrow_reader():

    sql = """
    SELECT *
    FROM Reader
    WHERE ReaderID NOT IN
    (
        SELECT ReaderID
        FROM BorrowRecord
    )
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 当前借阅中的读者

def current_borrow_reader():

    sql = """
    SELECT DISTINCT
        r.ReaderID,
        r.ReaderName,
        r.Phone
    FROM Reader r
    INNER JOIN BorrowRecord b
        ON r.ReaderID = b.ReaderID
    WHERE b.ReturnDate IS NULL
    ORDER BY r.ReaderID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询指定读者借阅历史

def get_reader_history(reader_id):

    sql = """
    SELECT
        br.RecordID,
        bk.BookName,
        br.BorrowDate,
        br.ReturnDate
    FROM BorrowRecord br
    INNER JOIN Book bk
        ON br.BookID = bk.BookID
    WHERE br.ReaderID = ?
    ORDER BY br.BorrowDate DESC
    """

    cursor.execute(sql, (reader_id,))

    return cursor.fetchall()
from db import conn, cursor


# ===========================
# 查询全部出版社
# ===========================
def get_all_publishers():

    sql = """
    SELECT
        PublisherID,
        PublisherName,
        Address,
        Phone
    FROM Publisher
    ORDER BY PublisherID
    """

    cursor.execute(sql)

    return cursor.fetchall()


# ===========================
# 根据编号查询出版社
# ===========================
def get_publisher_by_id(publisher_id):

    sql = """
    SELECT *
    FROM Publisher
    WHERE PublisherID = ?
    """

    cursor.execute(sql, (publisher_id,))

    return cursor.fetchone()


# ===========================
# 根据出版社名称模糊查询
# ===========================
def search_publisher(publisher_name):

    sql = """
    SELECT *
    FROM Publisher
    WHERE PublisherName LIKE ?
    ORDER BY PublisherID
    """

    cursor.execute(sql, (f"%{publisher_name}%",))

    return cursor.fetchall()


# ===========================
# 根据地址查询
# ===========================
def search_address(address):

    sql = """
    SELECT *
    FROM Publisher
    WHERE Address LIKE ?
    ORDER BY PublisherID
    """

    cursor.execute(sql, (f"%{address}%",))

    return cursor.fetchall()


# ===========================
# 根据电话查询
# ===========================
def search_phone(phone):

    sql = """
    SELECT *
    FROM Publisher
    WHERE Phone LIKE ?
    ORDER BY PublisherID
    """

    cursor.execute(sql, (f"%{phone}%",))

    return cursor.fetchall()


# ===========================
# 添加出版社
# ===========================
def add_publisher(publisher_name,
                  address,
                  phone):

    sql = """
    INSERT INTO Publisher
    (
        PublisherName,
        Address,
        Phone
    )
    VALUES
    (
        ?,?,?
    )
    """

    cursor.execute(sql,
                   (
                       publisher_name,
                       address,
                       phone
                   ))

    conn.commit()


# ===========================
# 修改出版社
# ===========================
def update_publisher(publisher_id,
                     publisher_name,
                     address,
                     phone):

    sql = """
    UPDATE Publisher
    SET
        PublisherName=?,
        Address=?,
        Phone=?
    WHERE PublisherID=?
    """

    cursor.execute(sql,
                   (
                       publisher_name,
                       address,
                       phone,
                       publisher_id
                   ))

    conn.commit()


# ===========================
# 删除出版社
# ===========================
def delete_publisher(publisher_id):

    sql = """
    DELETE
    FROM Publisher
    WHERE PublisherID=?
    """

    cursor.execute(sql, (publisher_id,))

    conn.commit()


# ===========================
# 出版社数量
# ===========================
def count_publishers():

    sql = """
    SELECT COUNT(*)
    FROM Publisher
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]


# ===========================
# 查询出版社出版图书（连接查询）
# ===========================
def get_publisher_books():

    sql = """
    SELECT
        p.PublisherID,
        p.PublisherName,
        b.BookName,
        b.Author,
        b.Price
    FROM Publisher p
    INNER JOIN Book b
        ON p.PublisherID = b.PublisherID
    ORDER BY p.PublisherID
    """

    cursor.execute(sql)

    return cursor.fetchall()


# ===========================
# 统计各出版社图书数量
# ===========================
def publisher_book_count():

    sql = """
    SELECT
        p.PublisherID,
        p.PublisherName,
        COUNT(b.BookID) AS BookCount
    FROM Publisher p
    LEFT JOIN Book b
        ON p.PublisherID = b.PublisherID
    GROUP BY
        p.PublisherID,
        p.PublisherName
    ORDER BY BookCount DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()


# ===========================
# 查询没有图书的出版社
# ===========================
def publisher_without_books():

    sql = """
    SELECT *
    FROM Publisher
    WHERE PublisherID NOT IN
    (
        SELECT PublisherID
        FROM Book
    )
    """

    cursor.execute(sql)

    return cursor.fetchall()


# ===========================
# 查询指定出版社所有图书
# ===========================
def get_books_by_publisher(publisher_id):

    sql = """
    SELECT
        BookID,
        BookName,
        Author,
        Price,
        PublishDate,
        Status
    FROM Book
    WHERE PublisherID=?
    ORDER BY BookID
    """

    cursor.execute(sql, (publisher_id,))

    return cursor.fetchall()
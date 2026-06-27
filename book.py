from db import conn, cursor



# 查询全部图书

def get_all_books():

    sql = """
    SELECT
        BookID,
        BookName,
        Author,
        Price,
        PublishDate,
        Status,
        PublisherID,
        CategoryID
    FROM Book
    ORDER BY BookID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 根据编号查询图书

def get_book_by_id(book_id):

    sql = """
    SELECT *
    FROM Book
    WHERE BookID = ?
    """

    cursor.execute(sql, (book_id,))

    return cursor.fetchone()



# 根据书名模糊查询

def search_book(book_name):

    sql = """
    SELECT *
    FROM Book
    WHERE BookName LIKE ?
    ORDER BY BookID
    """

    cursor.execute(sql, (f"%{book_name}%",))

    return cursor.fetchall()



# 根据作者查询

def search_author(author):

    sql = """
    SELECT *
    FROM Book
    WHERE Author LIKE ?
    ORDER BY BookID
    """

    cursor.execute(sql, (f"%{author}%",))

    return cursor.fetchall()



# 根据状态查询

def get_book_by_status(status):

    sql = """
    SELECT *
    FROM Book
    WHERE Status = ?
    ORDER BY BookID
    """

    cursor.execute(sql, (status,))

    return cursor.fetchall()



# 根据出版社查询

def get_book_by_publisher(publisher_id):

    sql = """
    SELECT *
    FROM Book
    WHERE PublisherID = ?
    ORDER BY BookID
    """

    cursor.execute(sql, (publisher_id,))

    return cursor.fetchall()



# 根据分类查询

def get_book_by_category(category_id):

    sql = """
    SELECT *
    FROM Book
    WHERE CategoryID = ?
    ORDER BY BookID
    """

    cursor.execute(sql, (category_id,))

    return cursor.fetchall()



# 添加图书

def add_book(book_name,
             author,
             price,
             publish_date,
             status,
             publisher_id,
             category_id):

    sql = """
    INSERT INTO Book
    (
        BookName,
        Author,
        Price,
        PublishDate,
        Status,
        PublisherID,
        CategoryID
    )
    VALUES
    (
        ?,?,?,?,?,?,?
    )
    """

    cursor.execute(sql,
                   (
                       book_name,
                       author,
                       price,
                       publish_date,
                       status,
                       publisher_id,
                       category_id
                   ))

    conn.commit()



# 修改图书

def update_book(book_id,
                book_name,
                author,
                price,
                publish_date,
                status,
                publisher_id,
                category_id):

    sql = """
    UPDATE Book
    SET
        BookName=?,
        Author=?,
        Price=?,
        PublishDate=?,
        Status=?,
        PublisherID=?,
        CategoryID=?
    WHERE BookID=?
    """

    cursor.execute(sql,
                   (
                       book_name,
                       author,
                       price,
                       publish_date,
                       status,
                       publisher_id,
                       category_id,
                       book_id
                   ))

    conn.commit()



# 删除图书

def delete_book(book_id):

    sql = """
    DELETE
    FROM Book
    WHERE BookID=?
    """

    cursor.execute(sql, (book_id,))

    conn.commit()



# 图书数量

def count_books():

    sql = """
    SELECT COUNT(*)
    FROM Book
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 平均价格

def average_price():

    sql = """
    SELECT AVG(Price)
    FROM Book
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 最贵图书

def max_price():

    sql = """
    SELECT MAX(Price)
    FROM Book
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 最便宜图书

def min_price():

    sql = """
    SELECT MIN(Price)
    FROM Book
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 出版社连接查询

def get_book_with_publisher():

    sql = """
    SELECT
        b.BookID,
        b.BookName,
        b.Author,
        p.PublisherName,
        b.Price,
        b.Status
    FROM Book b
    INNER JOIN Publisher p
    ON b.PublisherID=p.PublisherID
    ORDER BY b.BookID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 分类连接查询

def get_book_with_category():

    sql = """
    SELECT
        b.BookID,
        b.BookName,
        c.CategoryName,
        b.Author,
        b.Price,
        b.Status
    FROM Book b
    INNER JOIN Category c
    ON b.CategoryID=c.CategoryID
    ORDER BY b.BookID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 出版社+分类连接查询

def get_book_detail():

    sql = """
    SELECT
        b.BookID,
        b.BookName,
        b.Author,
        p.PublisherName,
        c.CategoryName,
        b.Price,
        b.PublishDate,
        b.Status
    FROM Book b
    INNER JOIN Publisher p
        ON b.PublisherID=p.PublisherID
    INNER JOIN Category c
        ON b.CategoryID=c.CategoryID
    ORDER BY b.BookID
    """

    cursor.execute(sql)

    return cursor.fetchall()
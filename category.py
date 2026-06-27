from db import conn, cursor



# 查询全部分类

def get_all_categories():

    sql = """
    SELECT
        CategoryID,
        CategoryName
    FROM Category
    ORDER BY CategoryID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 根据编号查询分类

def get_category_by_id(category_id):

    sql = """
    SELECT *
    FROM Category
    WHERE CategoryID = ?
    """

    cursor.execute(sql, (category_id,))

    return cursor.fetchone()



# 根据分类名称查询

def search_category(category_name):

    sql = """
    SELECT *
    FROM Category
    WHERE CategoryName LIKE ?
    ORDER BY CategoryID
    """

    cursor.execute(sql, (f"%{category_name}%",))

    return cursor.fetchall()



# 添加分类

def add_category(category_name):

    sql = """
    INSERT INTO Category
    (
        CategoryName
    )
    VALUES
    (
        ?
    )
    """

    cursor.execute(sql, (category_name,))

    conn.commit()



# 修改分类

def update_category(category_id,
                    category_name):

    sql = """
    UPDATE Category
    SET
        CategoryName=?
    WHERE CategoryID=?
    """

    cursor.execute(sql,
                   (
                       category_name,
                       category_id
                   ))

    conn.commit()



# 删除分类

def delete_category(category_id):

    sql = """
    DELETE
    FROM Category
    WHERE CategoryID=?
    """

    cursor.execute(sql, (category_id,))

    conn.commit()



# 分类数量

def count_categories():

    sql = """
    SELECT COUNT(*)
    FROM Category
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]



# 查询各分类图书（连接查询）

def get_category_books():

    sql = """
    SELECT
        c.CategoryID,
        c.CategoryName,
        b.BookID,
        b.BookName,
        b.Author,
        b.Price,
        b.Status
    FROM Category c
    INNER JOIN Book b
        ON c.CategoryID = b.CategoryID
    ORDER BY c.CategoryID,b.BookID
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询指定分类图书

def get_books_by_category(category_id):

    sql = """
    SELECT
        BookID,
        BookName,
        Author,
        Price,
        PublishDate,
        Status
    FROM Book
    WHERE CategoryID=?
    ORDER BY BookID
    """

    cursor.execute(sql, (category_id,))

    return cursor.fetchall()



# 统计各分类图书数量

def category_book_count():

    sql = """
    SELECT
        c.CategoryID,
        c.CategoryName,
        COUNT(b.BookID) AS BookCount
    FROM Category c
    LEFT JOIN Book b
        ON c.CategoryID = b.CategoryID
    GROUP BY
        c.CategoryID,
        c.CategoryName
    ORDER BY BookCount DESC
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询没有图书的分类

def empty_category():

    sql = """
    SELECT *
    FROM Category
    WHERE CategoryID NOT IN
    (
        SELECT CategoryID
        FROM Book
    )
    """

    cursor.execute(sql)

    return cursor.fetchall()



# 查询价格最高图书所属分类

def max_price_category():

    sql = """
    SELECT
        c.CategoryName,
        b.BookName,
        b.Price
    FROM Category c
    INNER JOIN Book b
        ON c.CategoryID=b.CategoryID
    WHERE b.Price=
    (
        SELECT MAX(Price)
        FROM Book
    )
    """

    cursor.execute(sql)

    return cursor.fetchall()
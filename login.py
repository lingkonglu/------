from db import conn, cursor


# ===========================
# 登录验证
# ===========================
def login(login_name, password):

    sql = """
    SELECT *
    FROM Admin
    WHERE LoginName = ?
    AND Password = ?
    """

    cursor.execute(sql, (login_name, password))

    return cursor.fetchone()


# ===========================
# 根据管理员编号查询
# ===========================
def get_admin_by_id(admin_id):

    sql = """
    SELECT *
    FROM Admin
    WHERE AdminID = ?
    """

    cursor.execute(sql, (admin_id,))

    return cursor.fetchone()


# ===========================
# 根据登录名查询
# ===========================
def get_admin_by_login(login_name):

    sql = """
    SELECT *
    FROM Admin
    WHERE LoginName = ?
    """

    cursor.execute(sql, (login_name,))

    return cursor.fetchone()


# ===========================
# 查询所有管理员
# ===========================
def get_all_admins():

    sql = """
    SELECT
        AdminID,
        AdminName,
        LoginName,
        Role
    FROM Admin
    ORDER BY AdminID
    """

    cursor.execute(sql)

    return cursor.fetchall()


# ===========================
# 判断登录名是否存在
# ===========================
def login_exists(login_name):

    sql = """
    SELECT COUNT(*)
    FROM Admin
    WHERE LoginName = ?
    """

    cursor.execute(sql, (login_name,))

    return cursor.fetchone()[0] > 0


# ===========================
# 添加管理员
# ===========================
def add_admin(admin_name,
              login_name,
              password,
              role):

    sql = """
    INSERT INTO Admin
    (
        AdminName,
        LoginName,
        Password,
        Role
    )
    VALUES
    (
        ?,?,?,?
    )
    """

    cursor.execute(sql,
                   (
                       admin_name,
                       login_name,
                       password,
                       role
                   ))

    conn.commit()


# ===========================
# 修改管理员信息
# ===========================
def update_admin(admin_id,
                 admin_name,
                 login_name,
                 password,
                 role):

    sql = """
    UPDATE Admin
    SET
        AdminName=?,
        LoginName=?,
        Password=?,
        Role=?
    WHERE AdminID=?
    """

    cursor.execute(sql,
                   (
                       admin_name,
                       login_name,
                       password,
                       role,
                       admin_id
                   ))

    conn.commit()


# ===========================
# 修改密码
# ===========================
def change_password(admin_id,
                    old_password,
                    new_password):

    sql = """
    UPDATE Admin
    SET Password=?
    WHERE AdminID=?
    AND Password=?
    """

    cursor.execute(sql,
                   (
                       new_password,
                       admin_id,
                       old_password
                   ))

    conn.commit()

    return cursor.rowcount > 0


# ===========================
# 删除管理员
# ===========================
def delete_admin(admin_id):

    sql = """
    DELETE
    FROM Admin
    WHERE AdminID=?
    """

    cursor.execute(sql, (admin_id,))

    conn.commit()


# ===========================
# 管理员数量
# ===========================
def count_admins():

    sql = """
    SELECT COUNT(*)
    FROM Admin
    """

    cursor.execute(sql)

    return cursor.fetchone()[0]
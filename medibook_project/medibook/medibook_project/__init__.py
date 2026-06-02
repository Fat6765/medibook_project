try:
    import pymysql

    pymysql.install_as_MySQLdb()
except Exception:
    # PyMySQL is optional; the project can still run with SQLite/PostgreSQL.
    pass

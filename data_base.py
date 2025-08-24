import pyodbc
from db_config import MySQLConfig


def connection_db(config):
    connection_string = (
        f'DRIVER={config.driver};'
        f'SERVER={config.server};'
        f'PORT={config.port};'
        f'DATABASE={config.database};'
        f'USER={config.user};'
        f'PASSWORD={config.password};'
    )
    return pyodbc.connect(connection_string)


connection = connection_db(MySQLConfig)

cursor = connection.cursor()
print(cursor.execute("SELECT * FROM users").fetchall())
connection.close()
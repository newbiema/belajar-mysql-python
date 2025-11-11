import mysql.connector


try:
    my_db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "pysql_db"
    )
    print("Databasenya Konek bang!!")
except mysql.connector.Error as err:
    print(f"Error: {err}")
    my_db = None


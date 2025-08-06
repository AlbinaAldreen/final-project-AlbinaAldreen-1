import mysql.connector                         #used code from class notes.
from mysql.connector import Error

def DBconnection(hostname, username, password, database):
    con = None
    try:
        con = mysql.connector.connect(
            host = hostname,
            user = username,
            password = password,
            database = database
        )
        print("Connection successfull")
    except Error as e:
        print("Connection unsuccessful due to Error ", e)
    return con

# Execute query function to read the rows from table
def execute_read_query(con, sql):
    mycursor = con.cursor(dictionary=True)
    rows = None
    try:
        mycursor.execute(sql)
        rows = mycursor.fetchall()
        return rows
    except Error as e:
        print("Erros is: ", e)

# Execute query function to insert the rows into table
def execute_update_query(con, sql):
    mycursor = con.cursor()
    try:
        mycursor.execute(sql)
        con.commit()
        print("DB update successfull")
    except Error as e:
        print("Error is : ", e)
        
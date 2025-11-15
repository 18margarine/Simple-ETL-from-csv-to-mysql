import mysql.connector

mydb = None
try:
    mydb = mysql.connector.connect(
        host='hostname',
        user='user',
        password='password',
        database='databasename'
    )
    mycursor = mydb.cursor()
    # delete_table = """
    #     DROP TABLE people;
    # """
    # TABLE FORMAT THAT WILL BE USED FOR THIS SIMPLE PROJECT
    create_table_sql = """
    CREATE TABLE people (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id VARCHAR(255),
        full_name VARCHAR(255),
        sex VARCHAR(10),
        birthday DATE
    )
    """
    mycursor.execute(create_table_sql)
    print('Table created')


except mysql.connector.Error as err:
    print(f'Error: {err}')
finally:
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()
        print('Disconnected')
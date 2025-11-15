import pandas as pd
import mysql.connector
from csv_reader import csv_to_db


filename = 'people-100.csv'
mydb = None
try:
    mydb = mysql.connector.connect(
        host='hostname',
        user= 'user',
        password='password',
        database='databasename'
    )

    mycursor = mydb.cursor()
    df = pd.read_csv(filename)
    formatted_df = csv_to_db(df)
    # ITERATE ON EACH ROW TO INSERT DATA IN DATABASE
    for index, row in formatted_df.iterrows():
        per_people = (row["User Id"], row["Full Name"],
                      row["Sex"], row["Date of birth"])
        data_insert = """
            INSERT INTO people (
                user_id,
                full_name,
                sex,
                birthday
            ) VALUES (%s, %s, %s, %s)
        """
        mycursor.execute(data_insert, per_people)

    mydb.commit()
    print('All changes committed.')

except mysql.connector.Error as err:
    print(f'Error: {err}')

mydb.close()
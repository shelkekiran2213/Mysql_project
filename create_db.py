import mysql.connector

conn =mysql.connector.connect(
    host="localhost",
    user="root",
    password="kiran"

)
cursor=conn.cursor()

#create a database
cursor.execute("create database if not exists company_db")
cursor.execute("use company_db")

#crate a table

cursor.execute("""
create table if not exists employees(
               id int auto_increment primary key,
               name varchar(50),
               salary int ,
               department varchar(50)
               )
               """)
print("Database and table created successfully")



conn.close()
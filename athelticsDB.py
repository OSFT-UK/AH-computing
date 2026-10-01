# Test the SQL connector package

import mysql.connector

con = mysql.connector.connect(user='root', password='', host='127.0.0.1', database='athletics_example')
c = con.cursor()

c.execute("""SELECT * FROM results""")

for row in c:
  print('Name', row[0])
  print('Year', row[1])
  print('Event', row[2])
  print('EventTime', row[3])
c.close()
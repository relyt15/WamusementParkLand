import pypyodbc as odbc # bE SURE TO INSTALL THIS FIRST. Also read text below this.
#First video by prof is unnecessary if you just watch the second but that guy is a lil more annoying to me than the first. The third vid seems to be about web applications at some point.

DRIVER_NAME = 'SQL SERVER' # Do not change this unless u know what it does.
SERVER_NAME = r'Wimdows/SQLEXPRESS' # Change this to match your server name, can use "SELECT @@ServerName" in SQL.
DATABASE_NAME = 'WamusementParkLand'

connection_string = f"""
    DRIVER={{{DRIVER_NAME}}};
    SERVER={SERVER_NAME};
    DATABASE={DATABASE_NAME};
    Trusted_Connection=yes;
"""

conn = odbc.connect(connection_string)
print(conn) # Test for connection.

# cursor = conn.cursor() # not sure what a cursor is, but is what we use.
#
# insert_query = """
# INSERT INTO EMPLOYEE (EMP_ID, EMP_HIREDATE, EMP_FNAME, EMP_LNAME)
# VALUES (?, ?, ?, ?);
# """ # This is the Query above, but we pass the values below.
#
# values = (11111, '2002-DEC-23', 'Luc', 'Chapman')
#
# cursor.execute(insert_query, values) # does the thing.
# conn.commit() # Don't commit before executing unless u r an idiot like me.

# cursor.close()
conn.close()
# This code works, I used it to add myself to the test database I made.
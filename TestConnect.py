import pypyodbc as odbc 

DRIVER_NAME = 'SQL SERVER'
SERVER_NAME = r'Wimdows\SQLEXPRESS' 
DATABASE_NAME = 'WamusementParkLand'

connection_string = f"""
    DRIVER={{{DRIVER_NAME}}};
    SERVER={SERVER_NAME};
    DATABASE={DATABASE_NAME};
    Trusted_Connection=yes;
"""
class SQLQueryError(Exception):
    def __init__(self, message):
        self.message = message

def execute_query(query, max_rows=1000):

    conn = odbc.connect(connection_string)
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        results = []
        while True:
            if cursor.description:
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchmany(max_rows)

                results.append({
                    "columns": columns,
                    "rows": rows,
                    "truncated": len(rows) == max_rows
                })
            else:
                count = cursor.rowcount
                if count >= 0:
                    results.append({"message": f"{count} rows affected"})
                else:
                    results.append({"message": "Completed Successfully"})
            if not cursor.nextset():
                break
        conn.commit()
        return results
    except odbc.Error as e:
        conn.rollback()
        raise SQLQueryError(str(e)) from e
    finally:
        conn.close()

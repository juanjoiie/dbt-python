import psycopg2

def db_credentials(db_connection: object, database: str) -> object:               
    connection_string = f"host={db_connection[database]['host']} \
                          dbname={db_connection[database]['name']} \
                          user={db_connection[database]['user']} \
                          password={db_connection[database]['password']} \
                          port={db_connection[database]['port']}"               
    return connection_string
    
def db_query(db_conn: str, query: object) -> object:
    try:
        with psycopg2.connect(db_conn) as conn:
            with conn.cursor() as cur:
                    cur.execute(query.read())
                    names = [ x[0] for x in cur.description]
                    results = cur.fetchall()
                    return results, names
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
    else:
        print(f"Connection string: '{db_conn}' cannot be parsed")
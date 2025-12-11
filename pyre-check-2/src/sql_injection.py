from taint_source import getUserInput
from taint_sink import run_sql

def runSqlInjection():
    username = getUserInput()
    query = f"select * from users where username = '{username}'"
    run_sql(query)

    
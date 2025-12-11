def execute_system(cmd:str) -> None:
    import os
    os.system(cmd)

def run_sql(query:str):
    print("Executing Sql",query)

def open_file(path:str):
    open(path,"r")

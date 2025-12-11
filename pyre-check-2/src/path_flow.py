from taint_source import getUserInput
from taint_sink import open_file

def manage_path(path:str):
    filename = getUserInput()
    open_file("/var/data/" + filename)
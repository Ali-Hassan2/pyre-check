from taint_source import getUserInput
from taint_sink import execute_system

def run_vulenrable_command():
    user_command = getUserInput()
    execute_system("ls"+user_command)


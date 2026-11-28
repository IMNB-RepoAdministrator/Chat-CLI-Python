from typing import Literal
from shared.file.get_log_path import get_log_path

class sv_logger:
    instance = None
    
    def __new__(cls, quiet : bool = False):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
            
            cls.buffer = []
            cls.quiet = quiet
            cls.path = get_log_path("server")

        return cls.instance
    
    # Public methods
    
    @classmethod
    def logged(
        cls, 
        debug_message,
        level : Literal[
            "DEBG",
            "WARN",
            "ERRR",
            "INFO"
        ]
    ):
        
        if cls.instance == None:
            return

        if not cls.quiet:
            print(f"[{level}] {debug_message}")
        
        cls.buffer.append(f"[{level}] {debug_message}\n")
    
    @classmethod
    def write(cls):
        if cls.instance == None:
            return

        cls.logged(f"Written log into file {cls.path}.", "INFO")
        
        with open(cls.path, "w+") as debug_file:
            for debug_lines in cls.buffer:
                debug_file.write(debug_lines)
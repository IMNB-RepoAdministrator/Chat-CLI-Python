import pathlib
import sqlite3

from .sv_logger import sv_logger

SHARED_ABSOLUTE_PATH = "/".join(str(pathlib.Path(__file__).resolve()).split("/")[:-3])
CURRENT_DIR = f"{SHARED_ABSOLUTE_PATH}/server"
CURRENT_DB_DIR = f"{CURRENT_DIR}/db"
CURRENT_DB_SCRIPTS_DIR = f"{CURRENT_DIR}/db_scripts"
CLIENT_DB = f"{CURRENT_DB_DIR}/client_db.db"
CLIENT_TABLE_NAME = "client_table"


class sv_registry:
    instance = None

    def __new__(cls):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
            cls._db_init()
            sv_logger.logged("Initialized registry database.", "DEBG")
    
        return cls.instance

    # Private method
    @classmethod
    def _db_init(cls):
        cls.client_db = sqlite3.connect(CLIENT_DB)
        cls.client_db.row_factory = sqlite3.Row
        
        with open(f"{CURRENT_DB_SCRIPTS_DIR}/client_db_initialize.sql", "r") as cl_db_init_scrp:
            cls.client_db.executescript(cl_db_init_scrp.read())
            cls.client_db.commit() 

    # Public method
    @classmethod
    def exist_client(cls, token):
        matched = cls.client_db.execute(
            f"select token from {CLIENT_TABLE_NAME} where token = (?);", 
            (token,)
        )
        
        status = matched.fetchall()

        if status == True:
            sv_logger.logged("Requested client is exist in database.", "INFO")
        
        else:
            sv_logger.logged("Request client is not exist in database.", "WARN")
            status = False
            
        return status
    
    @classmethod
    def add_client(cls, token):
        cls.client_db.execute(
            f"insert into {CLIENT_TABLE_NAME} value (token, acc_authed) values (?, False)", (token,)
        )

        sv_logger.logged("Successfully added client into database.", "DEBG")
        cls.client_db.commit()
    
    @classmethod
    def remove_client(cls, token):
        cls.client_db.execute(
            f"delete from {CLIENT_TABLE_NAME} where token = ?", (token,)
        )
        
        sv_logger.logged("Successfully removed client from database.", "DEBG")
        cls.client_db.commit()

    @classmethod
    def stop_registry(cls, debug = False):
        cls.client_db.close()
        sv_logger.logged("Closed registry database.", "DEBG")

        

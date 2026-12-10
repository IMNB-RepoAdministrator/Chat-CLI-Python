import pathlib
import sqlite3
import threading

from .sv_logger import sv_logger
from typing import Literal
from shared.extra.with_lock import with_lock

SHARED_ABSOLUTE_PATH = "/".join(str(pathlib.Path(__file__).resolve()).split("/")[:-3])
CURRENT_DB_DIR = f"{SHARED_ABSOLUTE_PATH}/db"
CURRENT_DB_SCRIPTS_DIR = f"{SHARED_ABSOLUTE_PATH}/db_scripts"
CLIENT_DB = f"{CURRENT_DB_DIR}/client_db.db"
CLIENT_TABLE_NAME = "client_table"


class sv_registry:
    instance = None

    def __new__(cls):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
            
            cls.Lock = threading.Lock()
            cls.client_db : sqlite3.Connection
            cls.token_register = {}
            cls._db_init()

            sv_logger.logged("Initialized registry database.", "DEBG")

        return cls.instance

    # Private method
    @classmethod
    @with_lock()
    def _db_init(cls):
        cls.client_db = sqlite3.connect(CLIENT_DB, check_same_thread=False)
        cls.client_db.row_factory = sqlite3.Row

        with open(f"{CURRENT_DB_SCRIPTS_DIR}/client_db_initialize.sql", "r") as cl_db_init_scrp:
            cls.client_db.executescript(cl_db_init_scrp.read())
            cls.client_db.commit() 
            
        return cls.client_db

    # Public method
    @classmethod
    @with_lock()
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
    @with_lock()
    def add_client(cls, token, username):
        cls.client_db.execute(
            f"insert into {CLIENT_TABLE_NAME} (token, username, online_status) values (?, ?, True)", (token, username,)
        )

        sv_logger.logged("Successfully added client into database.", "DEBG")
        cls.client_db.commit()
    
    @classmethod
    @with_lock()
    def remove_client(cls, token):
        cls.client_db.execute(
            f"delete from {CLIENT_TABLE_NAME} where token = ?", (token,)
        )
        
        sv_logger.logged("Successfully removed client from database.", "DEBG")
        cls.client_db.commit()

    @classmethod
    @with_lock()
    def stop_registry(cls):
        cls.client_db.close()
        sv_logger.logged("Closed registry database.", "DEBG")

    @classmethod
    @with_lock()
    def get_entry(cls, token, *entries : Literal["username", "online_status"]):
        fetched = cls.client_db.execute(
            f"select {entries} from {CLIENT_TABLE_NAME} if token = ?", (token, )
        )
        
        return fetched.fetchone()

    @classmethod
    @with_lock()
    def write_entry(cls, token, **entries):
        for attr in entries.items():
            cls.client_db.execute(
                f"update {CLIENT_TABLE_NAME} set {attr[0]} = {attr[1]} where token = (?)", (token,)
            )

        cls.client_db.commit()
        sv_logger.logged(f"Updated data of {token}: {entries}", "INFO")

    @classmethod
    @with_lock()
    def registrer_token(cls, token, pub_key, socket_dict):
        cls.token_register[token] = {"public_key" : pub_key, "socket_dict" : socket_dict}

    @classmethod
    @with_lock()
    def token_details(cls, token):
        return cls.token_register[token]
class client_register:
    instance = None
    
    def __new__(cls):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
            cls.pub_dict = {}
                
        return cls.instance
    
    @classmethod
    def add_pub_token(cls, token, pub):
        cls.pub_dict[token] = {"public-key" : pub}
    
    @classmethod 
    def get_pub_token(cls, token):
        return cls.pub_dict[token]["public-key"]
    
    @classmethod
    def add_pub_server(cls, pub):
        cls.pub_dict["server"] = {"public-key" : pub}
    
    @classmethod 
    def get_pub_server(cls):
        return cls.pub_dict["server"]["public-key"]
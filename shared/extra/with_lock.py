import threading

class with_lock:
    instance = None
        
    @classmethod
    def instantiate(cls):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
            cls.Lock = threading.Lock()
        
        return cls.instance
    
    @classmethod
    def __call__(cls, func):
        from functools import wraps
        
        wraps(func)
        def wrapper(*a, **ka):
            self_instance = cls.instantiate()
            
            with self_instance.Lock:
                return func(*a, **ka)
            
        return wrapper
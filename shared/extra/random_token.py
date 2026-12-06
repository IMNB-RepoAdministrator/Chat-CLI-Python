import random

def random_token(length = 12):
    token = ""
    
    while len(token) < length:
        codeword = random.randint(0, 127)
        
        if (ord("a") <= codeword <= ord("z")) or (ord("A") <= codeword <= ord("Z")):
            token += chr(codeword)
            continue

    return token
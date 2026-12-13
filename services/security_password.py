from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


def hash(password):
    return password_hash.hash(password)

def verify(password,hash):
    return password_hash.verify(password,hash)
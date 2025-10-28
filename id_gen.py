import string
import random

def id_gen(length=12):
    char = string.ascii_letters + string.digits + string.punctuation
    id_genered = "".join(random.choice(char) for _ in range (length))
    return id_genered

print(id_gen(14))
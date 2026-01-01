import random
import string

def gen_pass( length = 10 ) :
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice( characters ) for i in range( length ) )
    return password

pass_length=10
print( " Generated Password : ", gen_pass( pass_length ) )
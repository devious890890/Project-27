import random

chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]|;:',.<>?/"
password = "".join(random.choice(chars) for i in range(12))

print(password)
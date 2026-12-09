# Day 8: Word Pass

import load_data as ld
import os

f = os.path.basename(__file__)
day = f[3:5]

data = ld.load_data(f"example{day}.txt")
data = ld.load_data(f"input{day}.txt")

seed = data[0].split(':')[1].strip()
password_start = int(data[1].split(':')[1].strip())
password_length = int(data[2].split(':')[1].strip())

print(seed)
print(password_start)
print(password_length)

password = seed
i = 1
# string extension algorithm
while len(password) < password_start + password_length:
    str_to_copy = password[i-1:(2 * i)-1]
    password += str_to_copy[::-1]
    i += 1

print(password[password_start-1:password_start+password_length-1])

import random
import string
characters=string.ascii_letters + string.digits + string.punctuation
try:
   length=int(input("Enter Password Length : "))
   if length<4:
      print("Password length must be 4.")
   else:
      upper=random.choice(string.ascii_uppercase)
      lower=random.choice(string.ascii_lowercase)
      digit=random.choice(string.digits)
      symbol=random.choice(string.punctuation)
      password=upper+lower+digit+symbol
      for i in range(length-4):
          rand_char=random.choice(characters)
          password+=rand_char
      password=list(password)
      random.shuffle(password)
      password="".join(password)
      print("Your password is : ",password)
except ValueError:
   print("Enter a valid Number.")

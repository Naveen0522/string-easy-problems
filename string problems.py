# string is primitive data type 
# and its store single value
# it is a immutable (can not be changed)

# length()
# a="naveen"
# print(len(a))

# # index
# a="naveen"
# print(len(a)-1)

# # for loop in string 
# a="naveen"
# for i in a:
#     print(i)

# # now while loop 
# a="naveen"
# b=0
# while b<len(a):
#     print(a[b])
#     b=b+1

# index values showing 
# a="naveen"
# print("3 rd index char",a[3])

# "find a charcter  in string"
# a="naveen"
# for i in a:
#     if i=="a":
#         print(i)


# a="naveen"
# for i in a:
#     if i in "vee":
#         print(i)

# now using while 
# a="naveen"
# b=0
# while b<len(a):
#     if a[b]=="a":
#         print("fount ",a[b])
#     b=b+1

# find  how many time the letter "a" appear in "banana"
# o/p:3

# fr="banana"
# count=0
# for i in fr:
#     if i in "a":
#         count=count+1
# print(count)



# print all the characters in "education " that are not vowels

# o/p:d,c,t,

# a="education"
# for i in a:
#     if i not in "aeiou":
#         print(i)


# a="education"
# for i in a:
#     if i  in "aeiou":
#         print(i)

#  count how many time each character appears in "mississippi"

# a="mississippi"
# new=""
# for i in a:
#     if i not in new:
#         count=0
#         for j in a:
#             if i==j:
#                 count=count+1
#         print(i,count)
#         new=new+i

# find the all capital letters in  "Welcome To Python"

# a="Welcome To Python"
# upper=""
# for i in a:
#     if i.isupper():
#         upper=upper+i
# print(upper)

# print all characters at even indexes from "developers"
# a="developers"
# len1=0
# for i in a:
#     if len1%2==0:
#         print(i)
#     len1=len1+1

# replace all "a" with * in banana 
# expected:b*n*
# a="banana"
# b=a.replace("a","*")
# print(b)


#  sring slice 



# ✅ Easy (40 Questions)
# 1. Create a string with your name and print it.
# 2. Get the first character from the string.
# 3. Get the last character from the string.
# 4. Concatenate two strings.
# 5. Repeat a string 3 times.
# 6. Slice the first 5 characters.
# 7. Reverse a string using slicing.
# 8. Check if a substring exists in a string.
# 9. Find the length of a string.
# 10. Convert string to uppercase.
# 11. Convert string to lowercase.
# 12. Capitalize the first letter.
# 13. Convert a string to title case.
# 14. Remove leading spaces using lstrip().
# 15. Remove trailing spaces using rstrip().
# 16. Remove both ends’ spaces using strip().
# 17. Replace all spaces with underscores.
# 18. Count how many times a character appears.
# 19. Find index of a character using find().
# 20. Use rfind() to find last occurrence.
# 21. Use index() to find substring position.
# 22. Split a string by spaces.
# 23. Join a list of words into a string.
# 24. Check if string starts with "Hello".
# 25. Check if string ends with "world".
# 26. Check if a string is digit.
# 27. Check if a string is alphabet.
# 28. Check if a string is alphanumeric.
# 29. Get ASCII value of a character.
# 30. Convert ASCII to character.
# 31. Remove punctuation from string.
# 32. Swap case of all characters.
# 33. Count total words in a string.
# 34. Count total sentences in a string.
# 35. Convert string to list of characters.
# 36. Convert list of characters to string.
# 37. Pad string to the left with * to length 10.
# 38. Center align string using center().
# 39. Format string with variables using f-string.
# 40. Use % operator to format a string


# 1. Create a string with your name and print it.
a="naveen"
print(a)

#  2. Get the first character from the string.
a="naveen"
print(a[0])

# 3. Get the last character from the string.
a="naveena"
print(a[-1])

#  4. Concatenate two strings.

a="naveen"
b="vinod"
print(a+" "+b)

# 5. Repeat a string 3 times.

a="naveen"
print(a*3)

#  6. Slice the first 5 characters.

a="naveen"
print(a[0:5])

# 7. Reverse a string using slicing.
a="naveen"
print(a[::-1])


#  8. Check if a substring exists in a string.
a="naveen"
b=""
for i in a:
   if i not in b:
      b = b + i
   else:
       print(i, "substring is already exists")

#  9. Find the length of a string.

a="naveen"
print(len(a))

#  10. Convert string to uppercase.

a="naveen"
print(a.upper())

# 11. Convert string to lowercase.
a="naveen"
print(a.lower())
# 12. Capitalize the first letter.
a="naveen"
print(a.capitalize())

# 13. Convert a string to title case.
a="naveen vinod"
print(a.title())

# 14. Remove leading spaces using lstrip().

a="    naveen"
print(a.lstrip())

# 15. Remove trailing spaces using rstrip().
a="naveen      "
print(a.rstrip())

# 16. Remove both ends’ spaces using strip()
a="    naveen      "
print(a.strip())


# 17. Replace all spaces with underscores.
a="naveen"
print(a.replace("n","k"))
# 18. Count how many times a character appears.

a="naveen"
b=""
for i in a:
   count=0
   if i not in b:
      b=b+i
      for j in a:
         if i==j:
            count=count+1
      print(i ,count)

# 19. Find index of a character using find().
a="naveen"
print(a.find("a"),"19Q")
# 20. Use rfind() to find last occurrence.
text="hello naveen hello"
print(text.rfind("hello"),"20Q")
print(text.rfind("hi"),"20Q")

# 22. Split a string by spaces.
text="hello naveen hello"
print(text.split(" "),"22Q")

# 23. Join a list of words into a string.

text="hello naveen hello"
print(text.split(" "),"23Q")
print("".join(text),"23Q")



# 24. Check if string starts with "Hello".

a="hello world"
b="Hello world"
print(a.startswith("hello"),"24Q")
print(b.startswith("hello"),"24Q")


# 25. Check if string ends with "world".
a="hello world"
b="Hello world"
print(a.endswith("world"),"25Q")
print(b.startswith("world"),"25Q")

# 26. Check if a string is digit.
a=1234
b="1234"
print(b.isdigit(),"26Q")

# 27. Check if a string is alphabet.
a="naveen"
print(a.isalpha(),"27Q")

# 28. Check if a string is alphanumeric.
a="naveen123"
b="naveen"
print(a.isalnum(),"28Q")
print(b.isalnum(),"28Q")


# 29. Get ASCII value of a character.
a="12"
for i in a:
   print(i,ord(i))

b="a"
print(b,"->",ord(b))

c="1"
print(c,"->",ord(c))

# 30. Convert ASCII to character.

a=65
print(a,chr(a))

# 31. Remove punctuation from string.

# text="naveen@hi#%"
# b="@#%"
# c=""
# for i in text:
#    if i not in b:
#       c=c+i
# print(c)

import string
text="naveen@#$hello&^"
a=""
for i in text:
   if i not in string.punctuation:
      a+=i
print(a)



# 32. Swap case of all characters.

a="HELLO world"
print(a.swapcase())

# 33. Count total words in a string.
a="hello world"
words=a.split()
print(words)
print(len(words))
# 34. Count total sentences in a string.
sentence="hello world.my name is python.hello."
b=[i for i in sentence.split(".") if i.strip()]
print(len(b))

# 35. Convert string to list of characters.
a="naveen"
c=[b for b in a]
print(c)


a="naveen"
b=list(a)
print(b)

  
   
# 36. Convert list of characters to string.
a=["p","y","t","h","o","n"]
b="".join(a)
print(b)


# 37. Pad string to the left with * to length 10.
a="naveen"
b=a.rjust(10,"*")
print(b)

# 38. Center align string using center().
a="naveen"
b=a.center(12)
print(b)
c=a.center(12,"-")
print(c)

# 39. Format string with variables using f-string.
name="naveen"
age=24
print(f"my name is {name} and age is {age}")

# 40. Use % operator to format a string
name = "Naveen"
age = 25

# %s for string, %d for integer, %f for float
print("My name is %s and I am %d years old." % (name, age)) 
























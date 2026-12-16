s = "Hello, Python! Python is awesome."

#string slicing
print("String slicing example : ")
print("s[7:13] = ", s[7:13])

#searching
print("\n Searching example : ")
print("Index of 'Python' = ", s.find("Python"))
print("Count of 'Python' = ", s.count("Python"))

#Looping and counting
print("\n Looping and Counting example : ")
count = 0
for char in s :
    if char == 'o':
        count+=1
print("Count of 'o' = ", count)

#String Methods
print("\n String Methods example : ")
print("Uppercase : ", s.upper())
print("Lowercase : ", s.lower())
print("Replace 'Python' with 'Java' : ", s.replace("Python", "Java"))

#String Comparison 
print("\n String Comparison example : ")
s1 = "hello"
s2 = "Hello"
print("Comparison of 'hello' and 'Hello' : ", s1==s2)
print("Comparison ignoring case : ", s1.lower() == s2.lower())

#String Operations
print("\n String Operations example : ")
name = "mebius"
age = 18
print(f"My name is {name} and I am {age} years old.")

#remove duplicates from a set

s={
    1,3,4,3
}
print(s)
#count the unique words in a sentence
s="welcome"
l=[]
for i in s:
    if i not in l:
        l.append(i)
print(len(l))

#find the common elements of 2 set

s={1,2,3}
s2={5,6,3}
print(s&s2)

#find the vowels present in a string

s="hello"
l=[]
for i in s:
    if i not in l and i=='a' or i=='e' or i=='i'or i=='o' or i=='u':
        l.append(i)
print(l)

 #check whether all characters in a string are unique

s = input("Enter a string: ")

if len(s) == len(set(s)):
    print("All characters are unique")
else:
    print("Characters are not unique")

    #find the miising number in a set from 1 to n

n = int(input("Enter n: "))
li = list(map(int, input("Enter numbers: ").split()))

for i in range(1, n + 1):
    if i not in li:
        print(i)

#find the first repeated element in a set

li = [1, 2, 3, 4, 2, 5, 3]

seen = set()

for i in li:
    if i in seen:
        print("First repeated element:", i)
        break
    else:
        seen.add(i)

        #check whether a string is pangram

s = input("Enter a string: ")

alphabet = set("abcdefghijklmnopqrstuvwxyz")

if alphabet.issubset(set(s.lower())):
    print("Pangram")
else:
    print("Not a Pangram")

#add 80 and 90 using update
s={12,89}
print(s.update(80,90))
'''q1=input("string:")
q2=input("str2")
lst1=[]
lst2=[]

for ch in q1.lower():
    lst1.append(ch)

for ch in q2.lower():
    lst2.append(ch)
flag=0
for ch in lst1:
    if ch not in lst2:
        flag=1
        break

if flag==0:
    print("anagram")
else:
    print("not")


#find the missing number
nums=[11,12,13,15,16,17]
total=0
first=nums[0]
last=nums[-1]
for i in range(first,last+1):
   total=total+i

add=0
for i in nums:
   add=add+i

print("The missing no. is ",total-add)


var="aabbabccdssde"
letters=dict()
for ch in var:
    if ch in letters:
       letters[ch]=letters[ch]+1
    else:
       letters[ch]=1
print("freq")
print(letters)

'''



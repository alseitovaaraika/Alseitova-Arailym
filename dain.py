#1
a= int(input())
if (a%400) or(a%4==0 and a%100!=0):
    print("yes")
else:
   print("no")
#2
   n=int(input())
sum=0
for i in range(1, n+1):
    sum+=i
print(sum)
#3
n=int(input())
m= list(map(int,input().split()))
print(sum(m))
#4
n=int(input())
m= list(map(int,input().split()))
print(max(m))
#5
av=0
for i in range(n):
    if m[i]>0:
        av+=1
print(av)
#6
N=int(input())
while N>1:
    if N%2!=0:
        print("no")
        break
    N//=2
else :
    print("yes")

#7
n=int(input())
m= list(map(int,input().split()))
max= m[0]
aidi=1
for i in n:
    if m[i]<max:
        max=m[i]
        aidi+=i
print(aidi)
#8
n=int(input())
m=1
while m<=n:
    print(m, end=' ')
    power *=2


#9
n=int(input())
m= list(map(int,input().split()))
mini= min(m)
maxi=max(m)
for i in range(n):
    if m[i]==maxi:
        m[i]=mini
print(m)
#10
n=int(input())
m= list(map(int,input().split()))
m.sort()
m.reverse()
#11
n, l, r=map(int, input().split())
a=list(map(int, input().split()))
b=[]
for i in range(len(a)):
    if i>=l-1 and i<=r-1:
        b.append(a[i])
b.reverse() 
c=[]
j=0
for i in range(len(a)):
    if i>=l-1 and i<=r-1:
        c.append(b[j])
        j+=1
    else:
        c.append(a[i])
for x in c:
    print(x, end=' ')
#12
n=int(input())
a=list(map(int, input().split()))
for x in a:
    print(x**2, end=' ')
#13
n=int(input())
cnt=0
for i in range(1, n+1):
    if n%i==0: cnt+=1
if cnt==2: print("Yes")
else: print("No")

#14
n=int(input())
a=list(map(int, input().split()))
e=set(a) #removes duplicates, but doesn't sort 2 1 3 4
b=sorted(e) #1 2 3 4
c=[] #әр елемент неше рет кездеседі
d=[] #сол элементтер
for x in b:
    cnt=0
    for y in a:
        if x==y: cnt+=1
    c.append(cnt)
    d.append(x)
max_cnt=c[0]
for x in c:
    if x>max_cnt: max_cnt=x
for i in range(len(c)):
    if max_cnt==c[i]: 
        print(d[i]) #as 1st element is min
        break

#15
n=int(input())
a=[]
for i in range(n):
    s=input()
    a.append(s)
b=set(a)
print(len(b))

#16
n=int(input())
a=list(map(int, input().split()))
b=[]
for x in a:
    if x not in b:
        print("YES")
        b.append(x)
    else:
        print("NO")

#17
n=int(input())
a=[]
for i in range(n):
    s=input()
    a.append(s)
b=set(a)
cnt=0
for x in b:
    if a.count(x)==3: cnt+=1
print(cnt)
#18
n=int(input())
a=[] 
for i in range(n):
    s=input()
    a.append(s)
e=set(a) #removes duplicates, but not sorted, a,b,c..z
b=sorted(e) #sorted
c=[] #тура b жай келесі элемент бұрын болды ма соны тексеру үшін керемет
d=[] #стринг алғаш рет кіргендегі позиция сақтайды
for x in b:
    for i in range(len(a)):
        if x==a[i] and x not in c:
            c.append(x)
            d.append(i+1)
for i in range(len(c)):
    print(c[i], d[i])

#19
n=int(input())
my_dict={} #creating empty dictionary

for i in range(n):
    s,t=input().split() #Amina Kamila, inputing strings in one line
    if s not in my_dict: #егер кілт болмаса, жасаймын
        my_dict[s]=int(t)
    else:
        my_dict[s]+=int(t) #болса value ларын қосамын
a=dict(sorted(my_dict.items())) #dictionary sorting with dict(), sorted(), items() function

for key, value in a.items(): #outputing dictionary element with items() and format
    print(f"{key} {value}") 


#20
n = int(input())
my_dict = {}
answers=[]
for _ in range(n):
    parts = input().split()
    if parts[0] == "set":
        key = parts[1]
        value = parts[2]
        my_dict[key] = value
    elif parts[0] == "get":
        key = parts[1]
        if key in my_dict:
            answers.append(my_dict[key])
        else:
            answers.append("KE: no key", key, "found in the document")
for x in answers:
    print(x)
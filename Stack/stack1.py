str1=input()
stack=list(str1)
rev=""
while stack:
    rev+=stack.pop()
print(rev)
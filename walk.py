import os


#running walk
root=os.getcwd()
for a,b,c in os.walk(root):
    print(a)
    print(b)
    print(c)
    
 

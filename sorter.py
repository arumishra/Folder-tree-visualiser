import os
#we will sort the entire directory
root=os.getcwd()
files=os.listdir()


class File:
    def __init__(self,name,size):
        self.name=name
        self.size=size
       
    def get(self):
        return self.name,sel.size
        
        
        
#we will implement bfs to search all the files
fils=[]#we will append file paths here
folders=[]
folders.append(root)
while len(folders):
    folder=folders[0]
    os.chdir(folder)
    root=os.getcwd()
    folders.pop(0)
    if os.path.isdir(folder):
        files=os.listdir()
        for file in files:
            path=os.path.join(root,file)
            if os.path.isfile(path):
                fils.append(path)
                
        for file in files:
            path=os.path.join(root,file)
            if os.path.isdir(path):
                folders.append(path)
        

#now we have all the file paths in fils
objs=[]#for storing file objects
for file in fils:
    size=os.path.getsize(file)
    name=file.split("/")[-1]
    obj=File(name,size)
    objs.append(obj)

objs=sorted(objs,key=lambda x:x.size)

for obj in objs:
    print(f"file {obj.name} has size {obj.size}")
    
 







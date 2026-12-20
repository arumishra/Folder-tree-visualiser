import os
root=os.getcwd()
files=os.listdir()
folders=[]
fils=[]
fol=[]
folders.append(root)
#def bfs():
   # for folder in folders:
  #      print(folder)        
 #       os.chdir(folder)
#        folders.pop(0)
#        root=os.getcwd()
#        path=os.path.join(root,folder)
#        if os.path.isdir(path):
#            files=os.listdir()
#            for file in files:
#                path=os.path.join(root,file)
#                if os.path.isfile(path):
#                    fils.append(file)
#            for file in files:
#                path=os.path.join(root,file)
#                if os.path.isdir(path):
#                    folders.append(path)
#                    fol.append(path)


# while len(folder)!=0:
#os.chdir(folders[0])
#folders.pop(0)
#root=os.getcwd()
#path=os.payth.join(root,folder)
#if os.path.isdir(path):
#files=os.lisdir()
#for file in files:
#path=os.path.join(root,file)
#if os.path.isfile(path)
#fils.append(file)
#for file in files:
#path=os.path.join(root,file)
#if os.path.isdir(path):
#folders.append(path)
#fol.append(path)

#lets implement bfs 
while len(folders)!=0:
    os.chdir(folders[0])
    folders.pop(0)
    root=os.getcwd()
    if os.path.isdir(root):
        files=os.listdir()
        for file in files:
            path=os.path.join(root,file)
            if os.path.isfile(path):
                fils.append(file)
        for file in files:
            path=os.path.join(root,file)
            if os.path.isdir(path):
                folders.append(path)
                fol.append(file)




#bfs()


print(f"number of folders {len(fol)}\n")
print(f"number of files {len(fils)}\n")
print("the files are\n")
for file in fils:
    print(file)
print("the folders are\n")
for file in fol:
    print(file)


                    
        

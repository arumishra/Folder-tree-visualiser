import os
#lets implement dfs

root=os.getcwd()
files=os.listdir()
folders=[]
fis=[]
folders.append(root)

def dfs(path):
    os.chdir(path)
    root=os.getcwd()
    if os.path.isdir(root):
        #
        fils=os.listdir()
        for fil in fils:
            path=os.path.join(root,fil)
            if os.path.isfile(path):
                fis.append(path)
            
        
        for fil in fils:
            path=os.path.join(root,fil)
            if os.path.isdir(path):
                folders.append(fil)
                dfs(path)
    
    return fis,folders
    

#running dfs
dfs(root)    

print(f"the number of files is {len(fis)}\n")
print(f"the number of folders is {len(folders)}\n")


for file in fis:
    print(file)
 
 
for file in folders:
    print(file)

                
                
                
        


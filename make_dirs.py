import os
root=os.getcwd()
os.makedirs("dir1",exist_ok=True)
os.makedirs("dir2",exist_ok=True)
os.makedirs("dir3",exist_ok=True)
os.makedirs("dir4",exist_ok=True)
f=open('file1','w')
f.write("wrjhebge")
f.close()

f=open('file2','w')
f.write("wrkng")
f.close()

path3=os.path.join('dir1','file3')
path4=os.path.join('dir1','file4')
f=open(path3,'w')
f.write("wrkjfnkr")
f.close()
f=open(path4,'w')
f.write("wrjnfgwr")
f.close()

path5=os.path.join('dir2','file5')
path6=os.path.join('dir2','file6')
f=open(path5,'w')
f.write("wrjfwr")
f.close()
f=open(path6,'w')
f.write("r3fnikn3fiw")
f.close()

path7=os.path.join('dir4','file7')
path8=os.path.join('dir4','file8')
f=open(path7,'w')
f.write("wrifnwof")
f.close()
f=open(path8,'w')
f.write("wjhrfg last file")
f.close()










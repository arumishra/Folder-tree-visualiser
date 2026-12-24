import networkx as nx
import matplotlib.pyplot as plt
import os
G=nx.Graph()
root=os.getcwd()
files=os.listdir()
#lets perform bfs
folders=[]
fils=[]

folders.append(root)
G.add_node(root)
while len(folders)!=0:
    os.chdir(folders[0])
    yo=folders[0]
    folders.pop(0)
    root=os.getcwd()
    if os.path.isdir(root):
        files=os.listdir()
        for file in files:
            path=os.path.join(root,file)
            if os.path.isfile(path):
                fils.append(file)
                G.add_node(path)
                G.add_edge(yo,path)
                
        for file in files:
            path=os.path.join(root,file)
            if os.path.isdir(path):
                folders.append(path)
                G.add_node(path)
                G.add_edge(yo,path)
                

labels = {n: os.path.basename(n) for n in G}
nx.draw(G,labels=labels,with_labels=True)
plt.show()

for file in fils:
    print(file)









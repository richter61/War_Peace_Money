import networkx as nx
import csv

G = nx.Graph()

all_the_nodes = {}

with open('archive/dataStart/node3.csv', mode='r',encoding='utf-8') as file1:
    print("1")
    node_list = csv.reader(file1)
    for line in node_list:
       id = line[0]
       all_the_nodes[id] = [0,line[1]]
    print("2")

with open("archive/dataStart/l4.csv", mode='r',encoding='utf-8') as file2:
    print("3")
    connection_list = csv.reader(file2)
    for line2 in connection_list:
        starter = str(line2[0])

        node_count = 0
        node_of_interest = ""
        splitted = starter.split("+")

        for j in splitted:
            if j != "":
                node_count = node_count + 1
                node_of_interest = j

        if node_count == 1:
           all_the_nodes[node_of_interest][0] = line2[1]

        else:
            G.add_node(str(line2[0]), label=str(line2[0]), label_fr = "", quantity = int(line2[1]), size = int(line2[1]))
            for w in splitted:
                if w != "":
                    color_for_connection = all_the_nodes[w][1]
                    G.add_edge(str(line2[0]), w,color=str(color_for_connection), weight = int(line2[1]))

for key, value in all_the_nodes.items():
    sizee = int(value[0])
    if sizee == 0:
        sizee = 1
    G.add_node(str(key), label=str(key), label_fr = str(key), quantity = int(value[0]), size = int(sizee),color=str(value[1]))

print("4")

G = G.to_undirected()

print("5")

# 4. Write the graph to a GEXF file
nx.write_gexf(G, r"archive\l4.gexf")
    
print(G)
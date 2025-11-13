#importing libraries
import networkx as nx
import matplotlib.pyplot as plt

#Create Graphs
DG = nx.DiGraph()

#Creating relationships
members = ["Prof Solomon", "Ekow", "Lizzy", "Lydia", "Joseph", "Margaret", "Anthony", "Pearl"]

edges = [
		 #Prof Solomon is the supervisor
    ("Prof Solomon", "Lizzy"),
    ("Prof Solomon", "Ekow"),
    ("Prof Solomon", "Joseph"),
    ("Prof Solomon", "Margaret"),
    ("Prof Solomon", "Lydia"),
    ("Prof Solomon", "Anthony"),
    ("Prof Solomon", "Pearl"),
    ("Lizzy", "Ekow"),  # work together(Research Assistants)
    # Lizzy assists students
    ("Lizzy", "Joseph"),
    ("Lizzy", "Margaret"),
    ("Lizzy", "Lydia"),
    ("Lizzy", "Anthony"),
    # Ekow assists students
    ("Ekow", "Joseph"),
    ("Ekow", "Margaret"),
    ("Ekow", "Lydia"),
    ("Ekow", "Anthony"),
]
DG.add_edges_from(edges)



#draw the network
plt.figure(figsize=(8,6))
nx.draw(
	DG,
	node_color = "pink",
	node_size = 1200,
	with_labels = True,
	edge_color="gray",
	font_size = 10)
plt.title("Research Group Network", fontsize = 12)


#display
plt.show()

# Number of nodes and edges
num_nodes = DG.number_of_nodes()
num_edges = DG.number_of_edges()

# Degree distribution
degree_dict = dict(DG.degree())

# Check for isolated nodes
isolated_nodes = list(nx.isolates(DG))

print(f"Number of Nodes: {num_nodes}")
print(f"Number of Edges: {num_edges}")
print("Degree Distribution:")
for node, degree in degree_dict.items():
    print(f"  {node}: {degree}")

print(f"Isolated Nodes: {isolated_nodes if isolated_nodes else 'None'}")



import random

import numpy as np
import networkx as nx
from util import order_edges, draw_graph

def create_ring_edges(num_nodes: int, num_neighbors: int) -> list[tuple[int, int]]:
    """Creates the edges of a ring lattice where each node is connected to its `num_neighbors` nearest neighbors.

    Parameters:
        num_nodes: The number of nodes in the graph.
        num_neighbors: Each node is joined with its `num_neighbors` nearest neighbors in a ring topology (k must be even).
    Returns:
        edges: A list of edges represented as tuples (node1, node2).
    """
    if num_neighbors % 2 != 0:
        raise ValueError("num_neighbors must be even.")
    if num_neighbors >= num_nodes:
        raise ValueError("num_neighbors must be less than num_nodes.")

    edges = []
    for node in range(num_nodes):
        for j in range(1, num_neighbors // 2 + 1):
            neighbor = (node + j) % num_nodes
            edges.append((node, neighbor))

    return edges

def watts_strogatz_edges(num_nodes: int, num_neighbors: int, edges_rw: int) -> list[tuple[int, int]]:

    """Generates a Watts-Strogatz small-world graph by rewiring exactly m edges.
    Parameters:
        num_nodes: The number of nodes in the graph.
        num_neighbors: Each node is joined with its num_neighbors nearest neighbors in a ring topology (k must be even).
        edges_rw: The exact number of edges to rewire in the graph.
    Returns:
        edges: A list of edges represented as tuples (node1, node2).
    """
    if num_neighbors % 2 != 0:
        raise ValueError("neighbors must be even.")
    if edges_rw < 0 or edges_rw > (num_nodes * num_neighbors) // 2:
        raise ValueError("edges_rw must be between 0 and num_nodes * num_neighbors / 2.")
    
    ring_edges = create_ring_edges(num_nodes, num_neighbors)
    graph = nx.Graph(ring_edges)
    selected_edges = random.sample(ring_edges, edges_rw)
    ring_edges = set(ring_edges)
    for edge in selected_edges:
        node1, node2 = edge
        found = False
        while not found:
            random_node = random.randint(0, num_nodes - 1)
            # If the random node is not a neighbor of node1 and is not node1 itself
            if random_node not in graph.neighbors(node1) and random_node != node1: 
                # Also ensure that the new edge is not one of the original edges in the ring
                if (node1, random_node) not in ring_edges and (random_node, node1) not in ring_edges:
                    found = True
        graph.remove_edge(node1, node2)
        graph.add_edge(node1, random_node)

    edges = order_edges(list(graph.edges()))

    return edges

def watts_strogatz_graph(
        num_nodes: int, 
        num_neighbors: int, 
        edges_rw: int, 
        img_size: int = 256, 
        drift: float = 0, 
        **draw_kwargs
        ) -> tuple[np.ndarray, list[tuple[int, int]]]:
    """Generates a Watts-Strogatz small-world graph by rewiring exactly m edges.
    
    Parameters:
        num_nodes: The number of nodes in the graph.
        num_neighbors: Each node is joined with its num_neighbors nearest neighbors in a ring topology (k must be even).
        edges_rw: The exact number of edges to rewire in the graph.
        img_size: The size of the output image in pixels.
        drift: The maximum random displacement applied to each node's position.
        draw_kwargs: Additional keyword arguments for the draw_graph function.
    Returns:
        img: A numpy array representing the drawn graph image.
        edges: A list of edges represented as tuples (node1, node2).
    """

    edges = watts_strogatz_edges(num_nodes, num_neighbors, edges_rw)
    # We need to create the graph with `add_nodes_from` instead of `nx.Graph(edges)` because
    # the grid graph might have nodes with degree 0, which are not included in the edgelist
    graph = nx.Graph()
    graph.add_nodes_from(range(num_nodes))
    graph.add_edges_from(edges)

    pos = nx.shell_layout(
        graph,
        nlist=[[i for i in range(num_nodes)]]
        )

    # Normalize between 0 and img_size
    for idx, p in pos.items():
        dx, dy = random.uniform(-drift, drift), random.uniform(-drift, drift)
        pos[idx] = (img_size*(p[0]+0.5) + dx, img_size*(p[1]+0.5) + dy)

    img = draw_graph(graph, pos, img_size, **draw_kwargs)

    return img, edges       


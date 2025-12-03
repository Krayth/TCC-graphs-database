from pathlib import Path
import json
from PIL import Image
from .watts_strogatz_generation import watts_strogatz_graph

def generate_dataset(
        output_folder1: str | Path,
        output_folder2: str | Path, 
        edge_rewires: list[int], 
        num_items_per_class: int, 
        num_nodes: int,
        num_neighbors: int = 2,
        img_size: int = 256, 
        drift: int = 0) -> None:
    """Generates a dataset of Watts-Strogatz graphs, saving images and edge lists to the specified folder.

    Parameters:
        output_folder: The folder where images and edge lists will be saved.
        edge_rewires: List of integers specifying the number of edge rewires for each class.
        num_items_per_class: The number of unique graphs to generate for each class.
        num_nodes: Number of nodes in each graph.
        num_neighbors: Each node is joined with its `num_neighbors` nearest neighbors in a ring topology (default is 2).
        img_size: Size of the output images in pixels (default is 256).
        drift: Maximum random displacement applied to each node's position (default is 0).
    """

    edgelists1 = {}
    edgelists2 = {}


    for er in edge_rewires:
        if er == 1 and num_neighbors == 2:
            # For 1 rewire and 2 neighbors, there are only n*(n-3) unique graphs
            num_items = num_nodes * (num_nodes - 3)
            num_items = min(num_items, num_items_per_class)
        else:
            num_items = num_items_per_class

        splitter_cof = num_items//(num_items*0.2)
        graph_set = set()
        counter = 0
        while len(graph_set) < num_items:
            img, edges = watts_strogatz_graph(num_nodes, num_neighbors, er, img_size=img_size, drift=drift)
            edges = tuple(edges)
            if edges in graph_set:
                continue

            graph_set.add(edges)

            name = f"{er}_rewires_{counter:04d}"

            if counter%splitter_cof == 0:
                Image.fromarray(img).save(f"{output_folder2}/images/{name}.png")
                edgelists2[name] = edges
                json.dump(edgelists2, open(f"{output_folder2}/edgelists.json", "w"))

            else:
                Image.fromarray(img).save(f"{output_folder1}/images/{name}.png")
                edgelists1[name] = edges
                json.dump(edgelists1, open(f"{output_folder1}/edgelists.json", "w"))

            counter += 1

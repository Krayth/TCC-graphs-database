import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

def order_edges(edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Orders the edges of a graph in a consistent manner."""

    for idx, edge in enumerate(edges):
        if edge[0] > edge[1]:
            edges[idx] = (edge[1], edge[0])

    return sorted(edges)


def draw_graph(
        graph: nx.Graph, 
        pos: dict,
        img_size: int = 256,
        edge_color: str = "white",
        edge_width: int = 2,
        node_color: str = "red",
        node_size: int = 300,
        text_size: int = 12,
        text_color: str = "k"
        ) -> np.ndarray:
    """Draws a graph using NetworkX and Matplotlib.
    Parameters:
        graph: A NetworkX graph object.
        pos: A dictionary mapping node indices to (x, y) coordinates.
        img_size: The size of the output image in pixels.
        edge_color: The color for all the edges (e.g., 'blue', '#FF5733').
        edge_width: The width of the edges.
        node_color: The color of the nodes (e.g., 'red', '#00FF00').
        node_size: The size of the nodes.
        text_size: The font size of the index labels.
        text_color: The color of the index labels.
    Returns:
        img: A numpy array representing the drawn graph image.
    """

    num_nodes = len(graph)

    labels = {i: str(i) for i in range(num_nodes)}

    fig = plt.figure(facecolor="black", figsize=(img_size / 100, img_size / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor("black")  # Black background
    ax.axis("off")

    nx.draw_networkx_edges(
        graph, 
        pos, 
        width=edge_width,
        edge_color=edge_color,
        ax=ax
        )

    nx.draw_networkx_nodes(
        graph, 
        pos, 
        node_size=node_size, 
        node_color=node_color, 
        linewidths=None, 
        edgecolors=None, 
        ax=ax
        )

    nx.draw_networkx_labels(
        graph, 
        pos,
        labels,
        font_size=text_size,
        font_color=text_color,
        ax=ax
    )

    ax.set_aspect("equal", adjustable="box")
    #ax.set_xlim((0, img_size))
    #ax.set_ylim((0, img_size))
    fig.canvas.draw()
    img = np.asarray(fig.canvas.renderer.buffer_rgba())[..., :3]
    plt.close(fig)

    return img

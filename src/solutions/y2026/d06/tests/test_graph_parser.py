from src.solutions.y2026.d06.logic.parser import parse_undirected_graph


def test_undirected_graph_parser(input_reader):
    reader = input_reader(
        """
        7-8
        6-9,8
        1-4,6
        5-7,6,2
        9-2,4
        3-1
        8-3
        """
    )
    graph = parse_undirected_graph(reader)
    assert len(set(graph.nodes())) == 9

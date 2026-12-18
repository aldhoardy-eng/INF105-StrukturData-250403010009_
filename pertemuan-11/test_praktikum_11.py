"""Skrip pengujian otomatis (unittest) untuk modul praktikum_11.py."""

import unittest

from praktikum_11 import GraphList, GraphMatrix


class TestGraphImplementations(unittest.TestCase):
    """Pengujian unit untuk GraphMatrix dan GraphList."""

    def test_adjacency_matrix_undirected(self):
        """Menguji penambahan, pengecekan simetri, dan penghapusan sisi pada GraphMatrix."""
        gm = GraphMatrix(4, directed=False)
        gm.add_edge(0, 1)
        gm.add_edge(1, 2)

        self.assertTrue(gm.is_adjacent(0, 1))
        self.assertTrue(gm.is_adjacent(1, 0))
        self.assertFalse(gm.is_adjacent(0, 3))

        gm.remove_edge(0, 1)
        self.assertFalse(gm.is_adjacent(0, 1))
        self.assertFalse(gm.is_adjacent(1, 0))

    def test_adjacency_matrix_directed_and_bounds(self):
        """Menguji graf berarah dan validasi indeks di luar batas."""
        gm_dir = GraphMatrix(3, directed=True)
        gm_dir.add_edge(0, 2, weight=5)
        self.assertTrue(gm_dir.is_adjacent(0, 2))
        self.assertFalse(gm_dir.is_adjacent(2, 0))

        with self.assertRaises(IndexError):
            gm_dir.add_edge(0, 5)

    def test_graph_list_bfs_and_dfs(self):
        """Menguji traversal BFS dan DFS pada graf tak berarah."""
        gl = GraphList(directed=False)
        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri"),
        ]
        for u, v in edges:
            gl.add_edge(u, v)

        bfs_res = gl.bfs("Malang")
        dfs_res = gl.dfs("Malang")

        self.assertEqual(len(bfs_res), 5)
        self.assertEqual(len(dfs_res), 5)
        self.assertEqual(bfs_res[0], "Malang")
        self.assertEqual(dfs_res[0], "Malang")
        self.assertEqual(set(bfs_res), {"Malang", "Surabaya", "Blitar", "Mojokerto", "Kediri"})
        self.assertEqual(set(dfs_res), {"Malang", "Surabaya", "Blitar", "Mojokerto", "Kediri"})

    def test_cycle_detection_and_shortest_path(self):
        """Menguji deteksi siklus dan jalur terpendek BFS."""
        cyclic_graph = GraphList(directed=False)
        cyclic_graph.add_edge("A", "B")
        cyclic_graph.add_edge("B", "C")
        cyclic_graph.add_edge("C", "A")
        self.assertTrue(cyclic_graph.has_cycle_undirected())

        acyclic_graph = GraphList(directed=False)
        acyclic_graph.add_edge("A", "B")
        acyclic_graph.add_edge("B", "C")
        self.assertFalse(acyclic_graph.has_cycle_undirected())
        self.assertEqual(
            acyclic_graph.shortest_path_bfs("A", "C"),
            ["A", "B", "C"],
        )


if __name__ == "__main__":
    unittest.main()
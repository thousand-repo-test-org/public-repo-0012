"""Batch execution planner: groups topo-sorted nodes into parallel waves."""

from .graph import DepGraph


def waves(graph: DepGraph) -> list[list[str]]:
    order = graph.topo_order()
    depth: dict[str, int] = {}
    for node in order:
        deps = graph._deps.get(node, set())
        depth[node] = 1 + max((depth[d] for d in deps), default=-1)
    result: dict[int, list[str]] = {}
    for node, d in depth.items():
        result.setdefault(d, []).append(node)
    return [sorted(result[d]) for d in sorted(result)]

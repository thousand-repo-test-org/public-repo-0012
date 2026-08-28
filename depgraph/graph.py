"""Directed dependency graph with cycle detection and topo sort."""

from collections import defaultdict, deque


class CycleError(Exception):
    def __init__(self, cycle: list[str]):
        super().__init__(f"dependency cycle: {' -> '.join(cycle)}")
        self.cycle = cycle


class DepGraph:
    def __init__(self):
        self._deps: dict[str, set[str]] = defaultdict(set)
        self._nodes: set[str] = set()

    def add(self, node: str, depends_on: list[str] | None = None) -> None:
        self._nodes.add(node)
        for dep in depends_on or []:
            self._nodes.add(dep)
            self._deps[node].add(dep)

    def topo_order(self) -> list[str]:
        in_degree = {n: 0 for n in self._nodes}
        dependents: dict[str, list[str]] = defaultdict(list)
        for node, deps in self._deps.items():
            in_degree[node] = len(deps)
            for dep in deps:
                dependents[dep].append(node)
        ready = deque(sorted(n for n, d in in_degree.items() if d == 0))
        order: list[str] = []
        while ready:
            node = ready.popleft()
            order.append(node)
            for dependent in sorted(dependents[node]):
                in_degree[dependent] -= 1
                if in_degree[dependent] == 0:
                    ready.append(dependent)
        if len(order) != len(self._nodes):
            raise CycleError(self._find_cycle())
        return order

    def _find_cycle(self) -> list[str]:
        visiting: list[str] = []
        visited: set[str] = set()

        def visit(node: str) -> list[str] | None:
            if node in visiting:
                return visiting[visiting.index(node):] + [node]
            if node in visited:
                return None
            visiting.append(node)
            for dep in sorted(self._deps.get(node, ())):
                cycle = visit(dep)
                if cycle:
                    return cycle
            visiting.pop()
            visited.add(node)
            return None

        for node in sorted(self._nodes):
            cycle = visit(node)
            if cycle:
                return cycle
        return []

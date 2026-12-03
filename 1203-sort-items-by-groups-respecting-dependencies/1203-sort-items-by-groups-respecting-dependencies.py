from collections import defaultdict, deque


class Solution:

    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Assign unique group IDs to ungrouped items (-1)
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        # Graphs and in-degrees for items (0..n-1) and groups (0..total_groups-1)
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_grp = group[curr]
            for prev in beforeItems[curr]:
                # Item-level edge: prev -> curr
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Group-level edge if groups differ: group[prev] -> group[curr]
                prev_grp = group[prev]
                if prev_grp != curr_grp:
                    group_graph[prev_grp].append(curr_grp)
                    group_indegree[curr_grp] += 1

        def topo_sort(
            num_nodes: int, graph: dict[int, list[int]], indegree: list[int]
        ) -> list[int]:
            queue = deque([i for i in range(num_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in graph[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(total_groups, group_graph, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_graph, item_indegree)
        if not item_order:
            return []

        # Group items preserving their valid item-level topological order
        grouped_items = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        # Combine items according to the sorted group order
        result = []
        for grp in group_order:
            result.extend(grouped_items[grp])

        return result
import heapq

def bfs(problem, start_state):
    queue = [(start_state, [])]
    visited = set()
    while len(queue) > 0:
        node, seq = queue.pop(0)
        new_seq = seq + [node]
        neighbours = problem.neighbours(node)
        for neighbour,distance in neighbours:
            if neighbour in visited:
                continue
            visited.add(neighbour)
            if problem.is_goal(neighbour):
                return new_seq + [neighbour]
            queue.append((neighbour, new_seq))
    return None

def dfs(problem, start_state):
    visited = set()
    stack = [(start_state, None)]
    seq = []
    while len(stack) > 0:
        node, prev = stack.pop()
        while len(seq) > 0 and seq[-1] != prev:
            seq.pop()
        seq.append(node)
        neighbours = problem.neighbours(node)
        for neighbour,distance in neighbours:
            if neighbour in visited:
                continue
            visited.add(neighbour)
            if problem.is_goal(neighbour):
                return seq + [neighbour]
            stack.append((neighbour, node))
    return None

def idfs(problem, start_state):
    def first(l):
        return map(lambda x: x[0], l)
    limit = 1
    while True:
        stack = [(start_state, None, 1)]
        seq = []
        while len(stack) > 0:
            node, prev, depth = stack.pop()
            neighbours = problem.neighbours(node)
            while len(seq) > 0 and seq[-1] != prev:
                seq.pop()
            for neighbour,distance in neighbours:
                if neighbour in first(seq):
                    continue
                if problem.is_goal(neighbour):
                    return seq + [neighbour]
                if depth < limit:
                    stack.append((neighbour, node, depth + 1))
        limit += 1
        print(limit)
        if limit >= 200:
            return None

def a_star(problem, start_state):
    queue = [(problem.heuristic(start_state), 0, start_state, [])]
    visited = set(start_state)
    while len(queue) > 0:
        _, d, state, seq = heapq.heappop(queue)
        new_seq = seq + [state]
        if problem.is_goal(state):
            return new_seq
        neighbours = problem.neighbours(state)
        for neighbour,distance in neighbours:
            if neighbour in visited:
                continue
            visited.add(neighbour)
            new_d = d + distance
            new_f = new_d + problem.heuristic(neighbour)
            queue.append((new_f, new_d, neighbour, new_seq))
    return None

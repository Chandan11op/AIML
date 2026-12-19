from collections import deque

def solve(initial, goal):

    queue = deque([(initial, [])])
    visited = {initial}

    while queue:

        current, path = queue.popleft()

        if current == goal:
            return path

        for i in range(len(current)):

            for j in range(len(current)):

                if i == j:
                    continue

                new_state = [list(s) for s in current]

                block = new_state[i].pop()

                new_state[j].append(block)

                new_state = tuple(tuple(s) for s in new_state if s)

                if new_state not in visited:

                    visited.add(new_state)

                    queue.append((new_state, path + [f"Move block {block}"]))

    return None


initial = (("A", "B"), ("C",))
goal = (("A",), ("C", "B"))

result = solve(initial, goal)

if result is not None:
    print("Solution Found!")

    for step in result:
        print(step)
else:
    print("No Solution")
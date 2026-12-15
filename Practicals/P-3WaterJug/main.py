from collections import deque

def water_jug(capacity1, capacity2, target):
    visited = set()
    queue = deque()


    queue.append((0, 0, []))

    while queue:
        jug1, jug2, path = queue.popleft()

        if jug1 == target or jug2 == target:
            path.append((jug1, jug2))

            print("solution Found:")
            for step in path:
                print(step)
            return
        
        if (jug1, jug2) in visited:
            continue

        visited.add((jug1, jug2))

        new_states =[

            (capacity1, jug2),
            (jug1, capacity2),
            (0,jug2),
            (jug1,0),
            (jug1 - min(jug1, capacity2 - jug2), 
            jug2 + min(jug1, capacity2 - jug2)),
            (jug1 + min(jug2, capacity1 - jug1), 
            jug2 - min(jug2, capacity1 - jug1)),

        ]

        for state in new_states:
            if state not in visited:
                queue.append((
                    state[0],
                    state[1],
                    path+[(jug1, jug2)]
                ))
    print("No of Solution Possible!")

water_jug(4,3,2)

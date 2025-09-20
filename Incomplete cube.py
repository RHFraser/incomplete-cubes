#Find the number of incomplete cubic wireframes which are a) 3D, b) fully connected, discounting rotational copies

permutations = set()
for i in range (12):
    permutations.add(frozenset({i}))
for i in range(10):
    permutations = permutations|set(map(lambda x: x|{i}, permutations))
#gives all combinations of edges except for complete cube

CONNECTIONS = [
    {1,2,8,9},
    {0,3,8,10},
    {0,3,9,11},
    {1,2,10,11},
    {8,5,6,9},
    {4,7,8,10},
    {4,7,9,11},
    {5,6,10,11},
    {0,1,4,5},
    {0,2,4,6},
    {1,3,5,7},
    {2,3,6,7}
    ]
#edge n is adjacent to all of CONNECTIONS[n]

def is_flat(edges: frozenset):
    if edges <= {0,1,2,3}:
        return(True)
    if edges <= {4,5,6,7}:
        return(True)
    if edges <= {0,4,8,9}:
        return(True)
    if edges <= {1,5,8,10}:
        return(True)
    if edges <= {2,6,9,11}:
        return(True)
    if edges <= {3,7,10,11}:
        return(True)
    return(False)

def is_connected(edges: frozenset):
    continuous_edges = set()
    start_edge = next(iter(edges)) #picks single edge from edges
    continuous_edges = continuous_edges | {start_edge}
    for j in range (7):
        for i in continuous_edges:
            continuous_edges = continuous_edges | (edges & CONNECTIONS[i]) #finds all edges that are within test set and connected to starting edge
    if continuous_edges == edges:
        return(True)
    return(False)

def yaw_rotation(edges: frozenset):
    rotated_edges = frozenset()
    POST_ROTATION = [1,3,0,2,5,7,4,6,10,8,11,9]
    for i in edges:
        rotated_edges = rotated_edges|{POST_ROTATION[i]}
    return(rotated_edges)

def pitch_rotation(edges: frozenset):
    rotated_edges = frozenset()
    POST_ROTATION = [9,2,6,11,8,1,5,10,0,4,3,7]
    for i in edges:
        rotated_edges = rotated_edges|{POST_ROTATION[i]}
    return(rotated_edges)

def roll_rotation(edges: frozenset):
    rotated_edges = frozenset()
    POST_ROTATION = [4,8,9,0,7,10,11,3,5,6,1,2]
    for i in edges:
        rotated_edges = rotated_edges|{POST_ROTATION[i]}
    return(rotated_edges)

def reverse_yaw_rotation(edges: frozenset):
    return(yaw_rotation(yaw_rotation(yaw_rotation((edges)))))

def reverse_pitch_rotation(edges: frozenset):
    return(pitch_rotation(pitch_rotation(pitch_rotation(edges))))

def reverse_roll_rotation(edges: frozenset):
    return(roll_rotation(roll_rotation(roll_rotation(edges))))

rotations = {
    0:yaw_rotation,
    1:pitch_rotation,
    2:roll_rotation,
    3:reverse_yaw_rotation,
    4:reverse_pitch_rotation,
    5:reverse_roll_rotation,
    6:yaw_rotation
    }
#repeated yaw to make sure rotated_cubes catches all orientations

def rotated_cubes(edges: frozenset):
    all_rotations = {edges}
    for i in range (7):
        all_rotations = all_rotations|set(map(rotations[i], all_rotations))
    all_rotations = all_rotations-{edges}
    return(all_rotations)


def is_rotation(edges: frozenset):
    for j in rotated_cubes(edges):
        if j in permutations:
            return(True)
    return(False)


for i in permutations:
    if is_flat(i):
        permutations = permutations - {i}
    if not is_connected(i):
        permutations = permutations - {i}
    if is_rotation(i):
        permutations = permutations - {i}

print(len(permutations))
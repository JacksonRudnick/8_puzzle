'''
Jackson Rudnick
CS 3385 - A3
'''

import random
import heapq
import copy

max_expansions = 10000000

goal_state = [[1, 2, 3], 
              [4, 5, 6], 
              [7, 8, 0]]

def generate_random_start_fixed_depth(depth):
    start_state = copy.deepcopy(goal_state)
    action_log = []

    for i in range(depth):
        actions = get_actions(start_state)

        if len(action_log) > 0:
            last_action = action_log[-1]
            if last_action == 'u':
                actions.remove('d')
            elif last_action == 'd':
                actions.remove('u')
            elif last_action == 'l':
                actions.remove('r')
            elif last_action == 'r':
                actions.remove('l')
        
        random_action = random.choice(actions)

        start_state = transition_model(start_state, random_action)
        action_log.append(random_action)

    return start_state

def print_state(state):
  print(f'{state[0][0]}|{state[0][1]}|{state[0][2]}')
  print('— — —')
  print(f'{state[1][0]}|{state[1][1]}|{state[1][2]}')
  print('— — —')
  print(f'{state[2][0]}|{state[2][1]}|{state[2][2]}\n')

def goal_test(state):
    return state == goal_state

def transition_model(state, action):
    new_state = copy.deepcopy(state)
    row, col = find_blank(new_state)

    if action == 'u':
        new_state[row][col], new_state[row-1][col] = new_state[row-1][col], new_state[row][col]
    elif action == 'd':
        new_state[row][col], new_state[row+1][col] = new_state[row+1][col], new_state[row][col]
    elif action == 'l':
        new_state[row][col], new_state[row][col-1] = new_state[row][col-1], new_state[row][col]
    elif action == 'r':
        new_state[row][col], new_state[row][col+1] = new_state[row][col+1], new_state[row][col]

    return new_state

def h1(state):
    misplaced_tiles = 0

    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal_state[i][j]:
                misplaced_tiles += 1

    return misplaced_tiles

def h2(state):
    sum_of_tile_distance = 0

    for i in range(3):
        for j in range(3):
            for a in range(3):
                for b in range(3):
                    sum_of_tile_distance += abs(i - a) + abs(j - b) if state[i][j] == goal_state[a][b] and state[i][j] != 0 else 0

    return sum_of_tile_distance

def get_actions(state):
    actions = []
    row, col = find_blank(state)

    if row > 0:
        actions.append('u')
    if row < 2:
        actions.append('d')
    if col > 0:
        actions.append('l')
    if col < 2:
        actions.append('r')

    return actions

def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return (i, j)
    return None

def breadth_first_search(start_state):
    frontier = []
    expansion_count = 0

    heapq.heappush(frontier, (0, (start_state, [])))

    while 1:
        curr_cost, curr_node = heapq.heappop(frontier)

        curr_state = curr_node[0]
        curr_path = curr_node[1]

        expansion_count+=1

        if (curr_state == goal_state):
            #print(frontier)
            return curr_path, expansion_count

        if expansion_count > max_expansions:
            return None, expansion_count
        
        curr_actions = get_actions(curr_state)

        if len(curr_path) > 0:
            last_action = curr_path[-1]

            if last_action == 'u':
                curr_actions.remove('d')
            elif last_action == 'd':
                curr_actions.remove('u')
            elif last_action == 'l':
                curr_actions.remove('r')
            elif last_action == 'r':
                curr_actions.remove('l')

        for action in curr_actions:
            next_state = transition_model(curr_state, action)
            next_path = copy.deepcopy(curr_path)
            next_path.append(action)
            next_value = len(next_path)

            heapq.heappush(frontier, (next_value, (next_state, next_path)))

def greedy_search(start_state, heuristic):
    expanded_states = set()
    frontier = []
    expansion_count = 0

    heapq.heappush(frontier, (heuristic(start_state), (start_state, [])))
    expanded_states.add(str(start_state))

    while 1:
        curr_cost, curr_node = heapq.heappop(frontier)

        curr_state = curr_node[0]
        curr_path = curr_node[1]

        expansion_count+=1

        if (curr_state == goal_state):
            #print(frontier)
            return curr_path, expansion_count

        if expansion_count > max_expansions:
            return None, expansion_count
        
        curr_actions = get_actions(curr_state)

        if len(curr_path) > 0:
            last_action = curr_path[-1]

            if last_action == 'u':
                curr_actions.remove('d')
            elif last_action == 'd':
                curr_actions.remove('u')
            elif last_action == 'l':
                curr_actions.remove('r')
            elif last_action == 'r':
                curr_actions.remove('l')

        for action in curr_actions:
            next_state = transition_model(curr_state, action)
            next_path = copy.deepcopy(curr_path)
            next_path.append(action)
            next_value = heuristic(next_state)

            if str(next_state) in expanded_states:
                continue

            heapq.heappush(frontier, (next_value, ((next_state, next_path))))

            expanded_states.add(str(next_state))

    return ['oh no'], -1

'''
f(n) = g(n) + h(n)
g(n) is path cost
h(n) is heuristic estimate
'''
def a_star_search(start_state, heuristic):
    expanded_states = set()
    frontier = []
    expansion_count = 0

    heapq.heappush(frontier, (heuristic(start_state), (start_state, [], 0)))

    while 1:
        curr_cost, (curr_state, curr_path, g_cost) = heapq.heappop(frontier)

        expansion_count+=1

        if curr_state == goal_state:
            return curr_path, expansion_count

        if expansion_count > max_expansions:
            return None, expansion_count
        
        actions = get_actions(curr_state)

        if len(curr_path) > 0:
            last_action = curr_path[-1]

            if last_action == 'u':
                actions.remove('d')
            elif last_action == 'd':
                actions.remove('u')
            elif last_action == 'l':
                actions.remove('r')
            elif last_action == 'r':
                actions.remove('l')

        for a in actions:
            next_state = transition_model(curr_state, a)
            next_path = copy.deepcopy(curr_path)
            next_path.append(a)
            next_value = g_cost + heuristic(next_state)

            if str(next_state) in expanded_states:
                continue

            heapq.heappush(frontier, (next_value, (next_state, next_path, g_cost + 1)))

            expanded_states.add(str(next_state))

    return ['oh no'], -1
    

if __name__ == "__main__":
    iterations = 100

    bfs_avg_nodes = 0
    bfs_avg_cost = 0

    greedy_h1_avg_nodes = 0
    greedy_h1_avg_cost = 0

    greedy_h2_avg_nodes = 0
    greedy_h2_avg_cost = 0

    a_star_h1_avg_nodes = 0
    a_star_h1_avg_cost = 0

    a_star_h2_avg_nodes = 0
    a_star_h2_avg_cost = 0

    for i in range(iterations):
        random_start = generate_random_start_fixed_depth(30)
        bfs_cost, bfs_node_count = breadth_first_search(random_start)
        bfs_avg_nodes += bfs_node_count
        bfs_avg_cost += len(bfs_cost)

        greedy_h1_cost, greedy_h1_node_count = greedy_search(random_start, h1)
        greedy_h1_avg_nodes += greedy_h1_node_count
        greedy_h1_avg_cost += len(greedy_h1_cost)

        greedy_h2_cost, greedy_h2_node_count = greedy_search(random_start, h2)
        greedy_h2_avg_nodes += greedy_h2_node_count
        greedy_h2_avg_cost += len(greedy_h2_cost)

        a_star_h1_cost, a_star_h1_node_count = a_star_search(random_start, h1)
        a_star_h1_avg_nodes += a_star_h1_node_count
        a_star_h1_avg_cost += len(a_star_h1_cost)

        a_star_h2_cost, a_star_h2_node_count = a_star_search(random_start, h2)
        a_star_h2_avg_nodes += a_star_h2_node_count
        a_star_h2_avg_cost += len(a_star_h2_cost)

    print(f'BFS Average Nodes: {bfs_avg_nodes/iterations}')
    print(f'BFS Average Cost: {bfs_avg_cost/iterations}')

    print(f'Greedy H1 Average Nodes: {greedy_h1_avg_nodes/iterations}')
    print(f'Greedy H1 Average Cost: {greedy_h1_avg_cost/iterations}')

    print(f'Greedy H2 Average Nodes: {greedy_h2_avg_nodes/iterations}')
    print(f'Greedy H2 Average Cost: {greedy_h2_avg_cost/iterations}')

    print(f'A* H1 Average Nodes: {a_star_h1_avg_nodes/iterations}')
    print(f'A* H1 Average Cost: {a_star_h1_avg_cost/iterations}')

    print(f'A* H2 Average Nodes: {a_star_h2_avg_nodes/iterations}')
    print(f'A* H2 Average Cost: {a_star_h2_avg_cost/iterations}')
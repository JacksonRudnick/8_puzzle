# -*- coding: utf-8 -*-
"""
ai_8-puzzle_starter_code_20250916.ipynb\
"""

import random
import heapq
import copy

goal_state = [[1, 2, 3],
              [4, 5, 6],
              [7, 8, 0]]


def generate_random_start_w_fixed_depth(depth):
  """
  # This function will produce start states that can be solved in <depth> actions
  # where <depth> is an integer value. I'd suggest starting small to avoid crashing.
  #
  """
  start_state = copy.deepcopy(goal_state)
  action_log = []

  for i in range(depth):
    actions = get_actions(start_state)

    # The following is to help avoid taking an action which simply reverses the
    # immediately preceding action.
    if len(action_log) > 0:
      last_action = action_log[-1] # This returns the last action done.
      if last_action == 'u':
        actions.remove('d')
      elif last_action == 'd':
        actions.remove('u')
      elif last_action == 'l':
        actions.remove('r')
      elif last_action == 'r':
        actions.remove('l')

    random_action_index = random.randint(0, len(actions) - 1)

    next_action = actions[random_action_index]

    start_state = transition_model(start_state, next_action)

    action_log.append(next_action)

  return start_state


def goal_test(state):
  """
  # If state is the same as goal_state, then the function returns True. Otherwise,
  # it returns False.
  """
  if state == goal_state:
    return True
  else:
    return False


def print_state(state):
  """
  # Prints the state with some formatting.
  """
  print(f'{state[0][0]}|{state[0][1]}|{state[0][2]}')
  print('— — —')
  print(f'{state[1][0]}|{state[1][1]}|{state[1][2]}')
  print('— — —')
  print(f'{state[2][0]}|{state[2][1]}|{state[2][2]}\n')


def get_blank_pos(state):
  """
  # For the given state, returns a tuple describing the position of the blank
  # such that blank_pos[0] is the row index and blank_pos[1] is the column index.
  """
  for row_index, row in enumerate(state):
    if 0 in row:
      col_index = row.index(0)
      blank_pos = (row_index, col_index)
      return blank_pos


def get_actions(state):
  """
  # Returns the available actions that can be taken from state.
  """
  actions = ['u', 'd', 'l', 'r']  # ie up, down, left, right

  # First, we need to know the position of the blank.
  blank_pos = get_blank_pos(state)

  # If the blank is on the top row (row_index == 0), then 'u' will not be a possible action.
  # On the other hand, if the blank is on the bottom row (row_index == 2), then 's' will not
  # be a possible action.
  if blank_pos[0] == 0:
    actions.remove('u')
  elif blank_pos[0] == 2:
    actions.remove('d')

  # If the blank is in the left column (col_index == 0), then 'l' will not be possible.
  # Else, if it is in the right column (col_index == 2), then 'r' will not be possible.
  if blank_pos[1] == 0:
    actions.remove('l')
  elif blank_pos[1] == 2:
    actions.remove('r')

  return actions
  

def transition_model(state, action):
  """
  # Given the current state and an action, return the state that would result
  # by carrying out the action from the state.
  """
  blank_pos = get_blank_pos(state)

  next_state = copy.deepcopy(state)

  if action == 'u':
    # The tile that will be switched will have the same column as the blank,
    # but will be one row higher (i.e., blank_pos[0] - 1)
    swap_pos = (blank_pos[0] - 1, blank_pos[1])

  elif action == 'd':
    # The tile to swap is below the blank, so it is in row blank_pos[0] + 1
    swap_pos = (blank_pos[0] + 1, blank_pos[1])

  elif action == 'l':
    # The tile to swap is to the left of the blank, so it is in column blank_pos[1] - 1
    swap_pos = (blank_pos[0], blank_pos[1] - 1)

  elif action == 'r':
    # The tile to swap is to the right of the blank, so it is in column blank_pos[1] + 1
    swap_pos = (blank_pos[0], blank_pos[1] + 1)

  # swap_pos[0] == row index of where the blank is going
  # swap_pos[1] == col index of where the blank is going
  tile_to_swap = state[swap_pos[0]][swap_pos[1]]

  next_state[blank_pos[0]][blank_pos[1]] = tile_to_swap
  next_state[swap_pos[0]][swap_pos[1]] = 0

  return next_state


def breadth_first_search(start_state):
  frontier = []
  expansion_count = 0

  heapq.heappush(frontier,
                (0, (start_state, [])))

  while frontier:
    curr_value, curr_node = heapq.heappop(frontier)

    curr_state = curr_node[0]
    curr_path = curr_node[1]

    expansion_count += 1  # x = x + 1

    if curr_state == goal_state:
      return curr_path, expansion_count

    # If it doesn't pass the goal test, we move on to generating child nodes.
    # Get available actions from current state
    curr_actions = get_actions(curr_state)

    # To help mitigate expanding nodes which have themselves as grandparent,
    # let's make sure to not consider any action which simply reverses whatever
    # the last action was. For example, if we just moved the blank up a space,
    # then it would be kind of silly to generate a node by moving the blank back
    # down, right? Note that we shouldn't do this if we are expanding the start
    # node, since no prior actions have been taken yet, which is the case when
    # len(curr_path) == 0.
    if len(curr_path) > 0:
        last_action = curr_path[-1] # This returns the last element in curr_path

        if last_action == 'u':
          curr_actions.remove('d')
        elif last_action == 'd':
          curr_actions.remove('u')
        elif last_action == 'l':
          curr_actions.remove('r')
        elif last_action == 'r':
          curr_actions.remove('l')

    # Generate child node from each action
    for action in curr_actions:

      next_state = transition_model(curr_state, action)
      next_path = copy.deepcopy(curr_path)
      next_path.append(action)
      next_value = len(next_path)

      # Add child to priority queue (our frontier)
      heapq.heappush(frontier, (next_value, (next_state, next_path)))


def h1(state):
  """
  # Implementation of heuristic h_1 from class.
  """
  tiles_out_of_place = 0

  for row_i, row in enumerate(goal_state):
    for col_i, correct_tile in enumerate(row):
      # print(f'row_i: {row_i}, row: {row}, col_i: {col_i}, correct_tile: {correct_tile}')

      if correct_tile != state[row_i][col_i]:
        tiles_out_of_place += 1

  return tiles_out_of_place


def greedy_search(start_state, heuristic):
  """
  # This implementation of greedy search uses a priority queue to keep up with the
  # search tree. The heapq package uses a priority queue that returns the item with
  # the smallest value first, which is what we want when actions have costs (rather than rewards).
  # For more on heapq, see https://docs.python.org/3/library/heapq.html.
  #
  # Greedy search algorithm: choose the cheapest node from the frontier based on
  # heuristic, and expand that node next.
  """
  expanded_states = set()
  frontier = []

  expansion_count = 0

  # First, we generate the root node of the search tree: start_state.
  heapq.heappush(frontier,
                 (heuristic(start_state), (start_state, [])))
  expanded_states.add(str(start_state))

  # As long as the frontier is not empty, this loop will continue.
  while frontier:


    # Expand the node with the smallest estimated cost according to the heuristic
    # curr_node = (curr_state, path_to_curr_state_from_start)
    curr_value, curr_node = heapq.heappop(frontier)
    curr_state = curr_node[0]
    curr_path = curr_node[1]

    expansion_count += 1

    '''
    print()
    print(f'Node expansion {expansion_count}')
    print('---------------------------------')
    print('current state:')
    print_state(curr_state)

    print(f'value of current state: {curr_value}\n')

    print('Actions from start to current state: ' + str(curr_path) + '\n')
    print('----------------------------------------\n')
    '''


    # This is just to avoid crashing.
    '''
    if expansion_count > 500:
      print(f'no solution was found after {expansion_count} node expansions.')
      return [':('], expansion_count
    '''


    # Check to see if we just expanded a goal node
    if goal_test(curr_state):
      return curr_path, expansion_count

    # If it doesn't pass the goal test, we move on to generating child nodes.
    # Get available actions from current state
    curr_actions = get_actions(curr_state)

    # To help mitigate expanding nodes which have themselves as grandparent,
    # let's make sure to not consider any action which simply reverses whatever
    # the last action was. For example, if we just moved the blank up a space,
    # then it would be kind of silly to generate a node by moving the blank back
    # down, right? Note that we shouldn't do this if we are expanding the start
    # node, since no prior actions have been taken yet, which is the case when
    # len(curr_path) == 0.
    if len(curr_path) > 0:
        last_action = curr_path[-1] # This returns the last element in curr_path

        if last_action == 'u':
          curr_actions.remove('d')
        elif last_action == 'd':
          curr_actions.remove('u')
        elif last_action == 'l':
          curr_actions.remove('r')
        elif last_action == 'r':
          curr_actions.remove('l')

    # Generate child node from each action
    for action in curr_actions:

      next_state = transition_model(curr_state, action)
      next_path = copy.deepcopy(curr_path)
      next_path.append(action)
      next_value = heuristic(next_state)

      if str(next_state) in expanded_states:
        continue

      # Add child to priority queue (our frontier)
      heapq.heappush(frontier, (next_value, (next_state, next_path)))

      expanded_states.add(str(next_state))

  return ['boo'], -1


if __name__ == '__main__':
  start = generate_random_start_w_fixed_depth(20)
  print_state(start)
  print()

  print('BFS:')
  bfs_solution, bfs_expansions = breadth_first_search(start)
  print(bfs_solution)
  print(len(bfs_solution))
  print('num expansions: ' + str(bfs_expansions))
  print()

  print('greedy w/ h1: ')
  greedy_h1_solution, greedy_h1_expansions = greedy_search(start, h1)
  print(greedy_h1_solution)
  print(len(greedy_h1_solution))
  print('num expansions: ' + str(greedy_h1_expansions))
100 Runs at 5 depth:
BFS Average Nodes: 40.92
BFS Average Cost: 5.0
Greedy H1 Average Nodes: 6.72
Greedy H1 Average Cost: 5.42
Greedy H2 Average Nodes: 6.0
Greedy H2 Average Cost: 5.0
A* H1 Average Nodes: 6.39
A* H1 Average Cost: 5.0
A* H2 Average Nodes: 6.0
A* H2 Average Cost: 5.0

100 Runs at 10 depth:
BFS Average Nodes: 582.03
BFS Average Cost: 9.62
Greedy H1 Average Nodes: 244.59
Greedy H1 Average Cost: 33.68
Greedy H2 Average Nodes: 64.57
Greedy H2 Average Cost: 16.5
A* H1 Average Nodes: 29.08
A* H1 Average Cost: 9.62
A* H2 Average Nodes: 13.62
A* H2 Average Cost: 9.64

100 Runs at 20 depth:
BFS Average Nodes: 71419.05
BFS Average Cost: 17.34
Greedy H1 Average Nodes: 579.42
Greedy H1 Average Cost: 65.08
Greedy H2 Average Nodes: 276.29
Greedy H2 Average Cost: 44.98
A* H1 Average Nodes: 1281.05
A* H1 Average Cost: 17.38
A* H2 Average Nodes: 186.57
A* H2 Average Cost: 17.42

I then tried to run it at 40 and then 30 depth and was unable to find a solution for bfs within 10,000,000 expansions.

BFS is always scarily high in expansion. I would basically never use it for any problem. Greedy h1 is okay but performs consistently worse than the other algorithms as well. Greedy h2, A\* h1, and A\* h2 are all well off algorithms that perform generally well. However, A\* h2 seems to be the best off in most cases. I think this is because h2 seems to generally be a better heuristic than h1.

Analysis. Briefly explain how you approached the analysis in step 2 and what your findings were. Based on your findings, answer the following two questions:

I approached the analysis by running the simulation at varying depths with 100 runs each. I believed this would give a broad picture of how the algorithms typically perform.

i. Which algorithm would you choose if you cared about finding a solution as fast as possible (time complexity)?

A\* h2 is the algorithm I would choose since it expands the average least amount of nodes in comparison to the others. A\* h1 and Greedy h2 also contend for this position but over average A\* h2 just does better

ii. Which algorithm would you choose if you cared about making sure you solved the puzzle in as few moves as possible (cost optimality)?

I have to say BFS because I know it always get the cost optimal option but A\* h2 still had the same average cost with less node expansion.

c. Reflection. Briefly answer the following: Was anything particularly easy or particularly hard about the project? Was there anything about A\* search that you better understand after implementing it? Or did it raise more questions than it answered? Feel free to tell me any other thoughts you have about this project.

There wasn't anything too hard about the project. I definitely feel like I understand all of the algorithms much better after I went back and redid a good majority of the code on my own.

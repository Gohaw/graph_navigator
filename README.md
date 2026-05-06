\# Graph Navigator



Console application for working with graphs: BFS, DFS, Dijkstra, JSON serialization.

Demonstrates OOP, MVC, Factory pattern, and testing.



\## Author

Gohaw



\## Description

Graph Navigator allows you to:

\- Create directed, undirected, and weighted graphs

\- Add/remove nodes and edges

\- Traverse graphs with BFS and DFS

\- Find shortest path (BFS for unweighted, Dijkstra for weighted)

\- Save and load graphs in JSON format



\## Architecture (MVC)

| Layer      | Files              | Responsibility     |

|------------|--------------------|--------------------|

| Model      | model/             | Data and logic     |

| View       | view/              | Console I/O        |

| Controller | main.py            | Orchestration      |



\### Patterns used

\- Factory (graph creation)

\- MVC (separation of concerns)

\- OOP (inheritance, encapsulation, polymorphism)



\## How to run

```bash

python main.py


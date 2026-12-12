# https://www.acmicpc.net/problem/1260
# 풀이 아이디어
# - 양방향 간선이므로 arr[s]와 arr[c]에 서로를 넣어 인접 리스트를 만든다.
# - "번호가 작은 정점부터 방문"해야 하므로 각 인접 리스트를 오름차순 정렬한다.
# - DFS: 재귀로 한 정점에 들어가면 방문 표시 후, 방문 안 한 이웃으로 끝까지 깊이 들어간다.
# - BFS: 큐에 넣을 때 방문 표시를 하고, 큐에서 꺼낸 순서대로 기록한다. (가까운 정점부터)

from collections import deque

N, M, V = map(int, input().split())
arr = [[] for _ in range(N + 1)]
for _ in range(M):
    s, c = map(int, input().split())
    arr[s].append(c)
    arr[c].append(s)


for i in range(1, N + 1):
    arr[i].sort()


# DFS
visited = [0] * (N + 1)
answer = []

def dfs(level):
    visited[level] = 1
    answer.append(level)
    for a in arr[level]:
        if visited[a] == 0:
            dfs(a)

dfs(V)
print(*answer)


# BFS
visited = [0] * (N + 1)
answer = []
visited[V] = 1
q = deque()
q.append(V)

while q:
    now = q.popleft()
    answer.append(now)
    for a in arr[now]:
        if visited[a] == 0:
            visited[a] = 1
            q.append(a)

print(*answer)

# 배운 점
# - ⚠️ 파이썬의 재귀 깊이 기본 한도는 1000이다. 정점이 1000개(최대)이고 1-2-3-...-1000처럼
#   일렬로 이어진 그래프면 DFS가 1000번 깊이 들어가서 RecursionError가 난다. (직접 실행해서 확인)
#   재귀 DFS를 쓸 때는 맨 위에 아래 두 줄을 넣는 습관을 들이자.
#     import sys
#     sys.setrecursionlimit(10**6)
# - BFS는 큐에 "넣을 때" 방문 표시를 해서, 같은 정점이 큐에 두 번 들어가지 않게 했다. 잘한 부분!
# - dfs(level)의 level은 백트래킹에서 "몇 번째 자리"라는 뜻으로 쓰던 이름이다.
#   여기서는 정점 번호라서 dfs(now)나 dfs(node)가 더 읽기 쉽다.


# ------------------------------------------------------------
# [다른 풀이 1] 재귀 한도 늘리기 + 함수로 정리
# - sys.setrecursionlimit로 재귀 한도를 늘려 RecursionError를 막는다.
# - DFS와 BFS를 함수로 나누면 visited를 함수 안에서 새로 만들어서 섞일 일이 없다.
# ------------------------------------------------------------
# import sys
# from collections import deque
# sys.setrecursionlimit(10**6)
# input = sys.stdin.readline
#
# N, M, V = map(int, input().split())
# graph = [[] for _ in range(N + 1)]
# for _ in range(M):
#     a, b = map(int, input().split())
#     graph[a].append(b)
#     graph[b].append(a)
# for nbrs in graph:
#     nbrs.sort()
#
# def dfs(node, seen, order):
#     seen[node] = True
#     order.append(node)
#     for nxt in graph[node]:
#         if not seen[nxt]:
#             dfs(nxt, seen, order)
#     return order
#
# def bfs(start):
#     seen = [False] * (N + 1)
#     seen[start] = True
#     order, q = [], deque([start])
#     while q:
#         node = q.popleft()
#         order.append(node)
#         for nxt in graph[node]:
#             if not seen[nxt]:
#                 seen[nxt] = True
#                 q.append(nxt)
#     return order
#
# print(*dfs(V, [False] * (N + 1), []))
# print(*bfs(V))


# ------------------------------------------------------------
# [다른 풀이 2] 스택으로 DFS (재귀 없이)
# - 재귀 대신 리스트를 스택으로 쓰면 재귀 한도 걱정이 없다.
# - 스택은 나중에 넣은 것이 먼저 나오므로, 작은 번호부터 방문하려면 이웃을 "큰 번호부터" 넣는다.
#   → reversed(graph[node])
# - 같은 정점이 스택에 여러 번 들어갈 수 있으므로, 꺼낼 때 이미 방문했으면 건너뛴다.
#   (넣을 때 표시하면 재귀 DFS와 방문 순서가 달라진다)
# ------------------------------------------------------------
# import sys
# from collections import deque
# input = sys.stdin.readline
#
# N, M, V = map(int, input().split())
# graph = [[] for _ in range(N + 1)]
# for _ in range(M):
#     a, b = map(int, input().split())
#     graph[a].append(b)
#     graph[b].append(a)
# for nbrs in graph:
#     nbrs.sort()
#
# seen = [False] * (N + 1)
# order = []
# stack = [V]
# while stack:
#     node = stack.pop()
#     if seen[node]:
#         continue
#     seen[node] = True
#     order.append(node)
#     for nxt in reversed(graph[node]):
#         if not seen[nxt]:
#             stack.append(nxt)
# print(*order)
#
# seen = [False] * (N + 1)
# seen[V] = True
# order, q = [], deque([V])
# while q:
#     node = q.popleft()
#     order.append(node)
#     for nxt in graph[node]:
#         if not seen[nxt]:
#             seen[nxt] = True
#             q.append(nxt)
# print(*order)

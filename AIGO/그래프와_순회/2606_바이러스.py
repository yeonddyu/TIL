# https://www.acmicpc.net/problem/2606
# 풀이 아이디어
# - 컴퓨터 = 정점, 연결 = 양방향 간선. 인접 리스트를 만든다.
# - 1번에서 DFS로 갈 수 있는 컴퓨터를 모두 방문하면서 개수(cnt)를 센다.
# - cnt에는 1번 컴퓨터 자신도 들어 있으므로, "1번을 통해 걸리는 컴퓨터 수"는 cnt - 1이다.

N = int(input())
M = int(input())
arr = [[] for _ in range(N + 1)]
for _ in range(M):
    s, c = map(int, input().split())
    arr[s].append(c)
    arr[c].append(s)

visited = [0] * (N + 1)
cnt = 0

def dfs(level):
    global cnt

    visited[level] = 1
    cnt += 1
    for a in arr[level]:
        if visited[a] == 0:
            dfs(a)


dfs(1)
print(cnt - 1)

# 배운 점
# - 1260 DFS와 BFS의 DFS를 그대로 응용했다. 여기서는 방문 순서가 아니라 "몇 개를 방문했나"만 필요하다.
# - 1번 자신을 빼는 -1을 잊지 않았다. 문제를 잘 읽은 부분!
# - 컴퓨터가 최대 100대라 이번엔 재귀 깊이 걱정이 없다. (1260처럼 1000개면 sys.setrecursionlimit 필요)
# - cnt를 따로 세지 않아도 방문이 끝난 뒤 sum(visited) - 1로 구할 수 있다. 그러면 global도 필요 없다.


# ------------------------------------------------------------
# [다른 풀이 1] BFS
# - 1번에서 시작해 연결된 컴퓨터를 큐로 넓게 퍼뜨린다. 바이러스가 퍼지는 모습과 비슷하다.
# - 재귀를 쓰지 않으므로 컴퓨터 수가 많아져도 재귀 한도 걱정이 없다.
# - 방문 표시가 끝나면 sum(visited) - 1이 답이다.
# ------------------------------------------------------------
# from collections import deque
#
# N = int(input())
# M = int(input())
# graph = [[] for _ in range(N + 1)]
# for _ in range(M):
#     a, b = map(int, input().split())
#     graph[a].append(b)
#     graph[b].append(a)
#
# infected = [False] * (N + 1)
# infected[1] = True
# q = deque([1])
# while q:
#     pc = q.popleft()
#     for nxt in graph[pc]:
#         if not infected[nxt]:
#             infected[nxt] = True
#             q.append(nxt)
#
# print(sum(infected) - 1)


# ------------------------------------------------------------
# [다른 풀이 2] 유니온 파인드 (Union-Find)
# - 연결된 컴퓨터끼리 같은 그룹으로 합친다(union). 그래프를 따라 이동하지 않는다.
# - 다 합친 뒤 "1번과 대표(루트)가 같은 컴퓨터" 수를 세면 된다.
# - find에서 루트를 찾아 올라가며 parent[x]를 한 칸 위(할아버지)로 바꿔 경로를 줄인다. (경로 압축)
#   재귀 없이 반복문으로 써서 재귀 한도 걱정도 없다.
# - 나중에 "두 정점이 같은 그룹인가?"를 여러 번 물어보는 문제에서 특히 유용하다.
# ------------------------------------------------------------
# N = int(input())
# M = int(input())
# parent = list(range(N + 1))
#
# def find(x):
#     while parent[x] != x:
#         parent[x] = parent[parent[x]]
#         x = parent[x]
#     return x
#
# def union(a, b):
#     ra, rb = find(a), find(b)
#     if ra != rb:
#         parent[rb] = ra
#
# for _ in range(M):
#     a, b = map(int, input().split())
#     union(a, b)
#
# root1 = find(1)
# print(sum(1 for pc in range(2, N + 1) if find(pc) == root1))

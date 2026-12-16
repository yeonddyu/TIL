# https://www.acmicpc.net/problem/2178
# 풀이 아이디어
# - 칸 사이 이동 비용이 모두 1인 격자에서 최단 거리 → BFS
# - BFS는 출발점에서 가까운 칸부터 차례로 방문하므로, 어떤 칸에 처음 도착했을 때의 거리가 곧 최단 거리다.
# - visited에 0/1 대신 "출발점부터 몇 번째 칸인지"를 적는다. 다음 칸 = 지금 칸 + 1
# - 칸 수에 시작 칸도 포함하므로 visited[0][0] = 1에서 시작하고, 답은 visited[N-1][M-1]

from collections import deque

N, M = map(int, input().split())
mmap = [list(map(int, input())) for _ in range(N)]

visited = [[0] * M for _ in range(N)]
visited[0][0] = 1
di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

q = deque()
q.append((0, 0))

while q:
    y, x = q.popleft()
    for i in range(4):
        dy = y + di[i]
        dx = x + dj[i]
        if dy < 0 or dx < 0 or dy > N-1 or dx > M-1: continue
        if mmap[dy][dx] == 0 or visited[dy][dx] != 0: continue
        visited[dy][dx] = visited[y][x] + 1
        q.append((dy, dx))

print(visited[N-1][M-1])

# 배운 점
# - visited 하나로 "방문 여부"(0이면 아직 안 감)와 "거리"를 함께 기록했다. 잘한 부분!
# - 이번에는 지도(mmap)를 건드리지 않고 visited를 따로 둬서 원래 미로가 그대로 남는다. (2667에서 배운 점 적용)
# - 1260~1012는 "몇 개인지"를 세는 BFS, 2178은 "몇 칸 만에 가는지"를 구하는 BFS. 거리 배열만 추가하면 된다.
# - 도착 칸에 닿아도 큐가 빌 때까지 계속 돈다. 답은 맞지만, 도착하면 바로 멈추면 더 빠르다. (다른 풀이 2)
# - dy, dx는 다음 칸 좌표이므로 ny, nx가 더 정확한 이름이다. (2667, 1012와 같은 점)


# ------------------------------------------------------------
# [다른 풀이 1] 미로 칸에 거리를 바로 적기
# - visited 없이 미로 자체에 거리를 덮어쓴다. 아직 안 간 길은 1, 간 칸은 2 이상이 된다.
# - 메모리를 아끼지만 원래 미로가 사라진다.
# - 주의: 출발 칸도 값이 1이라 이웃 칸이 출발 칸을 "안 간 칸"으로 보고 한 번 더 넣는다.
#   출발 칸은 도착 칸이 될 수 없어서(N, M ≥ 2) 답에는 영향이 없다.
# ------------------------------------------------------------
# import sys
# from collections import deque
# input = sys.stdin.readline
#
# N, M = map(int, input().split())
# maze = [list(map(int, input().strip())) for _ in range(N)]
#
# q = deque([(0, 0)])
# while q:
#     y, x = q.popleft()
#     for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
#         if 0 <= ny < N and 0 <= nx < M and maze[ny][nx] == 1:
#             maze[ny][nx] = maze[y][x] + 1
#             q.append((ny, nx))
#
# print(maze[N - 1][M - 1])


# ------------------------------------------------------------
# [다른 풀이 2] 거리(단계)별로 BFS + 도착하면 바로 종료
# - 큐를 "지금 거리에 있는 칸들"로 한 단계씩 통째로 처리하고, 단계가 끝날 때마다 dist += 1
# - BFS가 거리 순서대로 퍼져 나간다는 것이 코드에 그대로 보인다.
# - 도착 칸을 꺼내는 순간 답을 출력하고 끝내므로, 나머지 칸은 탐색하지 않는다.
# - 방문 표시는 set으로 한다.
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N, M = map(int, input().split())
# maze = [input().strip() for _ in range(N)]
#
# def shortest():
#     seen = {(0, 0)}
#     frontier = [(0, 0)]
#     dist = 1
#     while frontier:
#         nxt = []
#         for y, x in frontier:
#             if (y, x) == (N - 1, M - 1):
#                 return dist
#             for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
#                 if 0 <= ny < N and 0 <= nx < M and maze[ny][nx] == '1' and (ny, nx) not in seen:
#                     seen.add((ny, nx))
#                     nxt.append((ny, nx))
#         frontier = nxt
#         dist += 1
#
# print(shortest())

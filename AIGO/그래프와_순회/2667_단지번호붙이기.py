# https://www.acmicpc.net/problem/2667
# 풀이 아이디어
# - 지도의 칸 하나하나를 정점, 상하좌우로 붙은 집(1)끼리를 간선으로 보는 격자 그래프 문제.
# - 지도를 처음부터 끝까지 훑다가 1을 만나면 BFS로 연결된 집을 모두 방문하면서 개수를 센다. → 단지 하나
# - 방문한 집은 0으로 바꿔서 visited 배열 없이 다시 세지 않게 한다.
# - 단지 크기들을 모아 정렬한 뒤, 단지 수와 크기를 출력한다.

from collections import deque

N = int(input())
mmap = [list(map(int, input())) for _ in range(N)]

di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

def bfs(sty, stx):
    mmap[sty][stx] = 0
    size = 1

    q = deque()
    q.append((sty, stx))

    while q:
        nowy, nowx = q.popleft()

        for i in range(4):
            dy = nowy + di[i]
            dx = nowx + dj[i]
            if dy < 0 or dx < 0 or dy > N - 1 or dx > N - 1: continue
            if mmap[dy][dx] == 0: continue
            mmap[dy][dx] = 0
            size += 1
            q.append((dy, dx))

    return size


sizes = []
for i in range(N):
    for j in range(N):
        if mmap[i][j] == 1:
            sizes.append(bfs(i, j))

sizes.sort()

print(len(sizes))
for size in sizes:
    print(size)

# 배운 점
# - 1260, 2606의 BFS를 격자(2차원 지도)로 옮긴 문제. 인접 리스트 대신 방향 배열(di, dj)로 이웃을 찾는다.
# - 큐에 넣을 때 바로 0으로 바꿔서, 같은 집이 큐에 두 번 들어가지 않는다. 잘한 부분!
# - 지도를 직접 0으로 바꾸면 visited가 필요 없지만, 원래 지도가 사라진다. 지도를 다시 써야 하는 문제면 visited를 따로 두자.
# - dy, dx는 "이동량"처럼 보이는 이름인데 실제로는 다음 칸의 좌표다. ny, nx(next y, next x)가 더 정확하다.
# - 범위 검사는 0 <= ny < N and 0 <= nx < N 한 줄로 쓸 수 있다.


# ------------------------------------------------------------
# [다른 풀이 1] 재귀 DFS
# - 1을 만나면 상하좌우로 깊게 들어가며 방문한 집 수를 돌려받아 더한다.
# - N이 최대 25라 재귀 깊이가 최대 625(지그재그로 이어진 단지)라서 기본 한도 1000 안이다.
#   그래도 격자가 커지면 RecursionError가 나므로 setrecursionlimit를 넣어 둔다. (1260에서 배운 점)
# ------------------------------------------------------------
# import sys
# sys.setrecursionlimit(10**6)
#
# N = int(input())
# grid = [list(map(int, input())) for _ in range(N)]
#
# def dfs(y, x):
#     grid[y][x] = 0
#     cnt = 1
#     for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
#         ny, nx = y + dy, x + dx
#         if 0 <= ny < N and 0 <= nx < N and grid[ny][nx] == 1:
#             cnt += dfs(ny, nx)
#     return cnt
#
# towns = sorted(dfs(y, x) for y in range(N) for x in range(N) if grid[y][x] == 1)
# print('\n'.join(map(str, [len(towns)] + towns)))   # 단지가 0개여도 빈 줄 없이 출력


# ------------------------------------------------------------
# [다른 풀이 2] 단지 번호 붙이기 + Counter
# - 문제 이름처럼 각 집에 단지 번호(2, 3, 4, ...)를 직접 적는다. 1과 겹치지 않게 2부터 시작한다.
# - 번호를 다 붙인 뒤 Counter로 번호별 개수를 세면 단지 크기가 된다.
# - 스택으로 DFS를 해서 재귀 한도 걱정이 없다.
# - 지도에 번호가 남아서, 어떤 집이 몇 번 단지인지 나중에 다시 쓸 수 있다.
# ------------------------------------------------------------
# from collections import Counter
#
# N = int(input())
# grid = [list(map(int, input())) for _ in range(N)]
#
# label = 1
# for y in range(N):
#     for x in range(N):
#         if grid[y][x] != 1:
#             continue
#         label += 1
#         grid[y][x] = label
#         stack = [(y, x)]
#         while stack:
#             cy, cx = stack.pop()
#             for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
#                 if 0 <= ny < N and 0 <= nx < N and grid[ny][nx] == 1:
#                     grid[ny][nx] = label
#                     stack.append((ny, nx))
#
# count = Counter(v for row in grid for v in row if v >= 2)
# towns = sorted(count.values())
# print('\n'.join(map(str, [len(towns)] + towns)))

# https://www.acmicpc.net/problem/1012
# 풀이 아이디어
# - 배추밭을 격자 그래프로 보고, 상하좌우로 붙은 배추 묶음(연결 요소)의 개수를 센다. → 필요한 지렁이 수
# - 밭을 처음부터 훑다가 배추(1)를 만나면 BFS로 붙어 있는 배추를 모두 0으로 바꾸고 cnt += 1
# - 2667 단지번호붙이기와 같은 구조. 다른 점은 테스트 케이스가 여러 개이고, 지도 대신 배추 좌표가 주어진다는 것.

from collections import deque

T = int(input())
for _ in range(T):

    M, N, K = map(int, input().split())
    mmap = [[0] * N for _ in range(M)]
    for _ in range(K):
        i, j = map(int, input().split())
        mmap[i][j] = 1

    di = [-1, 1, 0, 0]
    dj = [0, 0, -1, 1]

    cnt = 0

    def dfs(sty, stx):
        q = deque()
        q.append((sty, stx))

        while q:
            nowy, nowx = q.popleft()
            for i in range(4):
                dy = nowy + di[i]
                dx = nowx + dj[i]
                if dy < 0 or dx < 0 or dy > M-1 or dx > N-1: continue
                if mmap[dy][dx] == 0: continue
                mmap[dy][dx] = 0
                q.append((dy, dx))

    for i in range(M):
        for j in range(N):
            if mmap[i][j] == 1:
                dfs(i, j)
                cnt += 1

    print(cnt)

# 배운 점
# - 입력 좌표는 (X, Y) = (가로, 세로)인데, mmap을 M행 × N열로 만들고 mmap[X][Y]에 넣었다.
#   밭을 90도 돌려 저장한 셈이지만, 배추 묶음의 개수는 돌려도 같아서 답은 맞다.
#   행·열 개수와 인덱스 순서를 같은 기준으로 맞췄기 때문에 IndexError도 나지 않는다.
# - 함수 이름은 dfs인데 deque의 popleft()를 쓰므로 실제로는 BFS다. → bfs로 부르는 게 정확하다.
# - 시작 칸을 0으로 바꾸지 않아서, 이웃 칸이 시작 칸을 다시 큐에 넣는다. (한 번 더 도는 것뿐이라 답은 맞음)
#   2667에서처럼 함수 첫 줄에 mmap[sty][stx] = 0을 넣으면 깔끔하다.
# - dy, dx는 다음 칸 좌표이므로 ny, nx가 더 정확한 이름이다. (2667과 같은 점)


# ------------------------------------------------------------
# [다른 풀이 1] 재귀 DFS + 빠른 입력
# - 밭이 최대 50×50이라 배추가 한 줄로 길게 이어지면 재귀 깊이가 최대 2500까지 간다.
#   기본 재귀 한도 1000을 넘으므로 setrecursionlimit가 꼭 필요하다. (2667은 625라 괜찮았음)
# - 입력 줄이 많으므로(K 최대 2500 × T) sys.stdin.readline으로 읽는다.
# - grid[y][x] = 세로, 가로 순서로 문제의 좌표 의미에 맞게 저장한다.
# ------------------------------------------------------------
# import sys
# sys.setrecursionlimit(10**6)
# input = sys.stdin.readline
#
# def dfs(y, x):
#     grid[y][x] = 0
#     for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
#         if 0 <= ny < N and 0 <= nx < M and grid[ny][nx] == 1:
#             dfs(ny, nx)
#
# answers = []
# for _ in range(int(input())):
#     M, N, K = map(int, input().split())          # M: 가로, N: 세로
#     grid = [[0] * M for _ in range(N)]
#     for _ in range(K):
#         x, y = map(int, input().split())
#         grid[y][x] = 1
#
#     worms = 0
#     for y in range(N):
#         for x in range(M):
#             if grid[y][x] == 1:
#                 dfs(y, x)
#                 worms += 1
#     answers.append(worms)
#
# print('\n'.join(map(str, answers)))


# ------------------------------------------------------------
# [다른 풀이 2] 배추 좌표 set으로 BFS
# - 2차원 밭을 만들지 않고, 배추가 있는 좌표만 set에 담는다.
# - set에서 하나 꺼내 BFS를 시작하고, 방문한 배추는 set에서 지운다. set이 빌 때까지 반복한 횟수가 답.
# - 범위 검사가 필요 없다. (밭 밖의 좌표는 애초에 set에 없음)
# - 배추가 적고 밭이 넓을 때 유리하다. (밭 전체가 아니라 배추 K개만 본다)
# ------------------------------------------------------------
# import sys
# from collections import deque
# input = sys.stdin.readline
#
# for _ in range(int(input())):
#     M, N, K = map(int, input().split())
#     cabbages = {tuple(map(int, input().split())) for _ in range(K)}
#
#     worms = 0
#     while cabbages:
#         start = cabbages.pop()
#         q = deque([start])
#         while q:
#             x, y = q.popleft()
#             for nxt in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
#                 if nxt in cabbages:
#                     cabbages.remove(nxt)
#                     q.append(nxt)
#         worms += 1
#
#     print(worms)

# https://www.acmicpc.net/problem/7576
# 풀이 아이디어
# - 처음부터 익은 토마토가 여러 개이고, 모두 동시에 퍼진다 → 익은 토마토를 전부 큐에 넣고 시작하는 "다중 시작점 BFS"
# - 큐에 (y, x, 날짜)를 함께 넣고, 안 익은 토마토(0)를 익히면서 날짜 + 1로 넣는다.
# - BFS는 날짜 순서대로 꺼내므로, 마지막으로 꺼낸 토마토의 날짜가 모두 익는 데 걸린 날 수다.
# - BFS가 끝난 뒤에도 0이 남아 있으면(벽(-1)에 막힌 토마토) -1

from collections import deque

M, N = map(int, input().split())
tomato = [list(map(int, input().split())) for _ in range(N)]

di = [-1, 1, 0, 0]
dj = [0, 0, -1, 1]

q = deque()
answer = 0

for i in range(N):
    for j in range(M):
        if tomato[i][j] == 1:
            q.append((i, j, 0))

def bfs():
    global answer

    while q:
        nowy, nowx, day = q.popleft()
        answer = day

        for i in range(4):
            dy = nowy + di[i]
            dx = nowx + dj[i]
            if dy < 0 or dx < 0 or dy > N-1 or dx > M-1: continue
            if tomato[dy][dx] != 0: continue
            tomato[dy][dx] = 1
            q.append((dy, dx, day + 1))

bfs()

for i in range(N):
    for j in range(M):
        if tomato[i][j] == 0:
            print(-1)
            exit()

print(answer)

# 배운 점
# - 2178은 시작점이 1개, 7576은 시작점이 여러 개. 시작점을 "전부" 큐에 먼저 넣기만 하면 BFS 코드는 그대로다.
# - 날짜를 큐에 같이 넣어서 거리 배열 없이 날짜를 셌다. 처음부터 다 익어 있으면 answer = 0이 그대로 출력된다.
# - 익힐 때 바로 1로 바꿔서 같은 토마토가 큐에 두 번 들어가지 않는다.
# - 1697에서 nx로 고쳤던 이름이 다시 dy, dx로 돌아갔다. 다음 칸 좌표는 ny, nx로 쓰자.
# - exit()는 대화형 셸용 함수라 환경에 따라 없을 수 있다. 끝낼 때는 sys.exit() 또는 결과를 변수에 담아 한 번만 출력하자.
# - global answer 대신 bfs()가 날짜를 return하게 하면 함수 밖 변수를 건드리지 않아 더 깔끔하다.
# - 상자가 최대 1000×1000이어도 입력 줄은 1000개뿐이라 input()으로 충분하다. (최대 입력 0.6초, 다른 풀이보다 빨랐음)
#   시간은 입력보다 칸 100만 개를 도는 BFS에서 대부분 쓰인다.


# ------------------------------------------------------------
# [다른 풀이 1] 상자에 날짜를 바로 적기
# - 익은 날짜를 토마토 칸에 직접 적는다. 처음 익은 토마토는 1, 하루 뒤에 익은 건 2, ...
# - 다 끝나면 상자에서 가장 큰 값 - 1이 걸린 날 수. 큐에 날짜를 넣지 않아도 된다.
# - 0이 남았는지는 any(0 in row for row in tomato)로 한 줄에 확인한다.
# ------------------------------------------------------------
# import sys
# from collections import deque
# input = sys.stdin.readline
#
# M, N = map(int, input().split())
# box = [list(map(int, input().split())) for _ in range(N)]
#
# q = deque((y, x) for y in range(N) for x in range(M) if box[y][x] == 1)
# while q:
#     y, x = q.popleft()
#     for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
#         if 0 <= ny < N and 0 <= nx < M and box[ny][nx] == 0:
#             box[ny][nx] = box[y][x] + 1
#             q.append((ny, nx))
#
# if any(0 in row for row in box):
#     print(-1)
# else:
#     print(max(map(max, box)) - 1)


# ------------------------------------------------------------
# [다른 풀이 2] 하루 단위로 BFS + 안 익은 토마토 개수 세기
# - 오늘 익은 토마토 목록(today)으로 내일 익을 토마토 목록(tomorrow)을 만들고, 하루가 끝날 때마다 days += 1
# - 처음에 안 익은 토마토 수(unripe)를 세어 두고 익힐 때마다 1씩 뺀다. → 마지막에 상자를 다시 훑지 않아도 된다.
# - 하루씩 진행하는 모습이 문제 상황과 그대로 겹쳐서 읽기 쉽다. (2178 다른 풀이 2와 같은 방식)
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# M, N = map(int, input().split())
# box = [list(map(int, input().split())) for _ in range(N)]
#
# today = [(y, x) for y in range(N) for x in range(M) if box[y][x] == 1]
# unripe = sum(row.count(0) for row in box)
# days = 0
#
# while today and unripe:
#     tomorrow = []
#     for y, x in today:
#         for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
#             if 0 <= ny < N and 0 <= nx < M and box[ny][nx] == 0:
#                 box[ny][nx] = 1
#                 unripe -= 1
#                 tomorrow.append((ny, nx))
#     today = tomorrow
#     days += 1
#
# print(days if unripe == 0 else -1)

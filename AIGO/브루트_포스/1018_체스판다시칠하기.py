# https://www.acmicpc.net/problem/1018
# 풀이 아이디어
# - 보드에서 8×8을 자를 수 있는 모든 시작점 (i, j)를 다 확인한다. (브루트 포스)
# - 시작점마다 "왼쪽 위가 B인 체스판"과 몇 칸이 다른지(cnt)를 센다.
#   (행 + 열)이 짝수인 칸은 B, 홀수인 칸은 W여야 한다.
# - 왼쪽 위가 W인 체스판은 모든 칸의 색이 반대이므로, 다른 칸 수가 64 - cnt다.
#   → 한 번만 세고 min(cnt, 64 - cnt)로 두 경우를 동시에 처리한다.

M, N = map(int, input().split())
mmap = [list(input()) for _ in range(M)]

def check(x, y):
    cnt = 0
    for di in range(8):
        for dj in range(8):
            if (di + dj) % 2 == 0:
                color = 'B'
            else:
                color = 'W'

            if mmap[x + di][y + dj] != color:
                cnt += 1

    return min(cnt, 64 - cnt)


mmin = 21e8
for i in range(M - 8 + 1):
    for j in range(N - 8 + 1):
        ret = check(i, j)
        if ret < mmin:
            mmin = ret

print(mmin)

# 배운 점
# - 64 - cnt 덕분에 두 가지 체스판을 따로 세지 않아도 된다.
# - 문제는 "N M" 순서(N = 세로)로 주지만, 여기서는 M을 세로로 썼다.
#   이름만 바뀌었고 세로·가로로 일관되게 써서 답은 맞다. 다른 문제에서는 이름을 문제와 맞추면 덜 헷갈린다.
# - 21e8은 float라서, 비교할 시작점이 하나도 없으면 2100000000.0이 출력된다.
#   이 문제는 보드가 항상 8×8 이상이라 괜찮지만, 다시 칠할 수 있는 최댓값인 64(int)로 두면 안전하다.


# ------------------------------------------------------------
# [다른 풀이 1] 기준 체스판을 미리 만들어 두고 비교
# - 왼쪽 위가 B인 8×8 체스판 문자열을 한 번만 만든다.
# - 비교는 zip과 sum으로 한 줄에 끝내서 if/else가 없어진다.
# ------------------------------------------------------------
# N, M = map(int, input().split())
# board = [input() for _ in range(N)]
#
# pattern = ['BW' * 4 if r % 2 == 0 else 'WB' * 4 for r in range(8)]
#
# best = 64
# for top in range(N - 7):
#     for left in range(M - 7):
#         diff = sum(a != b
#                    for r in range(8)
#                    for a, b in zip(board[top + r][left:left + 8], pattern[r]))
#         best = min(best, diff, 64 - diff)
# print(best)


# ------------------------------------------------------------
# [다른 풀이 2] 2차원 누적합  O(N × M)
# - 각 칸이 "왼쪽 위 B 체스판"과 다르면 1, 같으면 0으로 바꾼다.
# - 2차원 누적합을 만들어 두면 어느 8×8 구간이든 다른 칸 수를 O(1)에 구한다.
#   구간 합 = S[r2][c2] - S[r1][c2] - S[r2][c1] + S[r1][c1]
# - 이 문제(최대 50×50)는 브루트 포스로 충분하지만, 보드가 크고 K×K처럼
#   자르는 크기도 커지면 이 방법이 필요하다.
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N, M = map(int, input().split())
# board = [input().rstrip() for _ in range(N)]
# K = 8
#
# S = [[0] * (M + 1) for _ in range(N + 1)]
# for r in range(N):
#     for c in range(M):
#         wrong = (board[r][c] == 'B') != ((r + c) % 2 == 0)
#         S[r + 1][c + 1] = S[r][c + 1] + S[r + 1][c] - S[r][c] + wrong
#
# best = K * K
# for r in range(K, N + 1):
#     for c in range(K, M + 1):
#         diff = S[r][c] - S[r - K][c] - S[r][c - K] + S[r - K][c - K]
#         best = min(best, diff, K * K - diff)
# print(best)

# https://www.acmicpc.net/problem/2579
# 풀이 아이디어
# - 규칙: 한 번에 1칸 또는 2칸, 연속 3칸은 밟을 수 없음, 마지막 계단은 반드시 밟음
# - "몇 칸 연속으로 밟고 왔는지"를 상태로 나눠 2차원 dp로 저장한다.
#   dp[i][1] = i번째 계단을 밟았고, 바로 앞 계단은 건너뛴 경우 (i-2에서 2칸 점프) → 연속 1칸째
#   dp[i][2] = i번째 계단을 밟았고, 바로 앞 계단도 밟은 경우 (i-1에서 1칸) → 연속 2칸째
# - dp[i][1] = max(dp[i-2][1], dp[i-2][2]) + stairs[i]
#   dp[i][2] = dp[i-1][1] + stairs[i]   (i-1이 이미 연속 2칸째면 3연속이 되므로 [1]만 가능)
# - 마지막 계단은 반드시 밟으므로 답은 max(dp[N][1], dp[N][2])

N = int(input())

stairs = [0] * (N + 1)
for i in range(1, N + 1):
    stairs[i] = int(input())

dp = [[0] * 3 for _ in range(N + 1)]

dp[1][1] = stairs[1]

if N >= 2:
    dp[2][1] = stairs[2]
    dp[2][2] = stairs[1] + stairs[2]

for i in range(3, N + 1):
    dp[i][1] = max(dp[i-2][1], dp[i-2][2]) + stairs[i]
    dp[i][2] = dp[i-1][1] + stairs[i]

print(max(dp[N][1], dp[N][2]))


# 배운 점
# - dp[i][0]은 쓰지 않으므로 [0] * 3 대신 [0] * 2로 두고 인덱스를 0, 1로 써도 된다. (지금처럼 1, 2로 쓰면 의미가 바로 보여서 읽기 쉬움)
# - N = 1일 때 dp[2]를 만들면 인덱스 에러가 나므로 if N >= 2로 막은 것이 중요하다.


# ------------------------------------------------------------
# [다른 풀이 1] 1차원 dp: i번째 계단에 도착하는 마지막 두 걸음으로 나누기
# - i번째를 밟을 때 바로 앞 계단(i-1)을 밟았다면, 3연속을 피하려면 i-2는 건너뛰었어야 함
#   → i-3 → i-1 → i 경로: dp[i-3] + stairs[i-1] + stairs[i]
# - 바로 앞 계단을 건너뛰었다면 i-2 → i 경로: dp[i-2] + stairs[i]
# - dp[i] = max(dp[i-2], dp[i-3] + stairs[i-1]) + stairs[i]
# - 상태를 따로 나누지 않고 "경로의 마지막 모양"으로 경우를 나누는 방법
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# s = [0] + [int(input()) for _ in range(N)]
#
# dp = [0] * (N + 1)
# dp[1] = s[1]
# if N >= 2:
#     dp[2] = s[1] + s[2]
# for i in range(3, N + 1):
#     dp[i] = max(dp[i - 2], dp[i - 3] + s[i - 1]) + s[i]
#
# print(dp[N])


# ------------------------------------------------------------
# [다른 풀이 2] Top-down 메모이제이션 (위에서부터 거꾸로)
# - best(i, run) = i번째 계단을 run칸 연속으로 밟은 상태에서 i까지 얻을 수 있는 최대 점수
# - 맨 위 계단에서 시작해 "어디서 왔는지"를 재귀로 거슬러 내려감 (0번은 출발점, 계단 수에 안 셈)
# - 사용자 풀이의 dp[i][1], dp[i][2]를 재귀로 그대로 옮긴 것
# ------------------------------------------------------------
# from functools import lru_cache
#
# N = int(input())
# s = [0] + [int(input()) for _ in range(N)]
#
# @lru_cache(maxsize=None)
# def best(i, run):
#     if i == 0:                         # 출발점에서 2칸 점프로 2번 계단에 온 경우
#         return 0
#     if i == 1:                         # 1번 계단은 출발점에서 바로 와서 항상 연속 1칸째
#         return s[1] if run == 1 else -10**9
#     if run == 1:                       # 앞 계단은 건너뜀 → i-2에서 옴
#         return max(best(i - 2, 1), best(i - 2, 2)) + s[i]
#     return best(i - 1, 1) + s[i]       # 앞 계단도 밟음 → i-1이 연속 1칸째여야 함
#
# print(max(best(N, 1), best(N, 2)))

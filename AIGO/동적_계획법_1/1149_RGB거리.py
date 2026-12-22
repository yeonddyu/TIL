# https://www.acmicpc.net/problem/1149
# 풀이 아이디어
# - 이웃한 집(i-1, i)의 색만 다르면 조건을 모두 만족한다.
# - dp[i][c] = 1~i번 집을 칠하고, i번 집을 색 c로 칠했을 때의 최소 비용
#   → i번을 c로 칠하려면 i-1번은 c가 아닌 두 색 중 하나 → 그중 작은 값 + 이번 비용
#   dp[i][0] = min(dp[i-1][1], dp[i-1][2]) + cost[i][0]  (빨강)
# - 첫 집은 비용 그대로, 답은 마지막 집의 세 색 중 최솟값
# - "매번 가장 싼 색 고르기" 그리디는 틀린다. 이번에 싼 색이 다음 집의 싼 색을 막을 수 있음

N = int(input())

mmap = []
for _ in range(N):
    mmap.append(list(map(int, input().split())))

dp = [[0] * 3 for _ in range(N)]
dp[0] = mmap[0]

for i in range(1, N):
    dp[i][0] = min(dp[i-1][1], dp[i-1][2]) + mmap[i][0]
    dp[i][1] = min(dp[i-1][0], dp[i-1][2]) + mmap[i][1]
    dp[i][2] = min(dp[i-1][0], dp[i-1][1]) + mmap[i][2]

print(min(dp[N-1]))


# 배운 점
# - dp[0] = mmap[0]은 리스트를 복사하지 않고 같은 리스트를 가리키게 한다.
#   여기서는 dp[0]을 고치지 않아서 문제없지만, 나중에 dp[0][0] = ... 처럼 바꾸면 mmap[0]도 같이 바뀐다.
#   복사가 필요하면 dp[0] = mmap[0][:] 또는 list(mmap[0])


# ------------------------------------------------------------
# [다른 풀이 1] 직전 집 값만 변수 3개로 들고 가기 (메모리 O(1))
# - dp[i]는 dp[i-1]만 쓰므로 전체 표를 저장할 필요가 없다.
# - 튜플 동시 대입으로 세 값을 한 번에 갱신 (오른쪽은 모두 갱신 전 값으로 계산됨)
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# r, g, b = map(int, input().split())
# for _ in range(N - 1):
#     cr, cg, cb = map(int, input().split())
#     r, g, b = min(g, b) + cr, min(r, b) + cg, min(r, g) + cb
#
# print(min(r, g, b))


# ------------------------------------------------------------
# [다른 풀이 2] 입력 표에 바로 누적 + 색 개수가 늘어나도 쓰는 일반형
# - 새 리스트 없이 cost[i][c]에 "c로 칠했을 때의 누적 최소 비용"을 덮어쓴다.
# - "c가 아닌 색 중 최솟값"을 반복문으로 구해서, 색이 3개가 아니어도 그대로 쓸 수 있다.
# ------------------------------------------------------------
# N = int(input())
# cost = [list(map(int, input().split())) for _ in range(N)]
#
# for i in range(1, N):
#     for c in range(3):
#         cost[i][c] += min(cost[i - 1][k] for k in range(3) if k != c)
#
# print(min(cost[-1]))

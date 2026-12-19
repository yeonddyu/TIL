# https://www.acmicpc.net/problem/11047
# 풀이 아이디어
# - 동전 가치가 오름차순으로 주어지고, 각 동전이 바로 앞 동전의 배수라는 조건이 있다.
# - 그래서 큰 동전부터 쓸 수 있는 만큼 최대한 쓰는 그리디가 항상 최소 개수가 된다.
#   (큰 동전 1개는 작은 동전 여러 개로 정확히 나눠지므로, 큰 동전을 덜 쓰면 개수만 늘어남)
# - 뒤에서부터 돌면서 K // coin 개를 더하고, 남은 금액은 K % coin 으로 줄인다.

N, K = map(int, input().split())

coins = []
for _ in range(N):
    coins.append(int(input()))

cnt = 0
for i in range(N - 1, -1, -1):
    coin = coins[i]
    cnt += K // coin
    K %= coin

print(cnt)


# ------------------------------------------------------------
# [다른 풀이 1] reversed + divmod + 0원이면 바로 종료
# - 인덱스 대신 reversed(coins)로 큰 동전부터 바로 꺼낸다.
# - divmod(K, coin)은 몫과 나머지를 한 번에 돌려준다. (K // coin, K % coin)
# - K가 0이 되면 남은 동전은 볼 필요가 없으므로 break
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N, K = map(int, input().split())
# coins = [int(input()) for _ in range(N)]
#
# cnt = 0
# for coin in reversed(coins):
#     q, K = divmod(K, coin)
#     cnt += q
#     if K == 0:
#         break
#
# print(cnt)


# ------------------------------------------------------------
# [다른 풀이 2] 그리디가 왜 맞는지 확인하는 DP (작은 K에서만 사용)
# - dp[x] = 금액 x를 만드는 최소 동전 수. dp[x] = min(dp[x - coin] + 1)
# - 동전 조건이 없는 일반적인 경우(예: 1, 3, 4원으로 6원 → 그리디 3개, 정답 3+3 2개)에도 맞는 방법
# - 이 문제는 K가 최대 1억이라 DP는 시간·메모리 초과 → 배수 조건 덕분에 그리디로 O(N)에 풀 수 있음
# ------------------------------------------------------------
# N, K = map(int, input().split())
# coins = [int(input()) for _ in range(N)]
#
# INF = float('inf')
# dp = [0] + [INF] * K
# for x in range(1, K + 1):
#     for coin in coins:
#         if coin <= x and dp[x - coin] + 1 < dp[x]:
#             dp[x] = dp[x - coin] + 1
#
# print(dp[K])

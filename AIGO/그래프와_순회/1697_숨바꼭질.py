# https://www.acmicpc.net/problem/1697
# 풀이 아이디어
# - 수직선의 점 0~100000을 정점으로, x에서 x-1, x+1, 2x로 가는 이동을 간선(비용 1)으로 보는 그래프.
# - 모든 이동이 1초로 같으므로 N에서 K까지의 최단 시간 = BFS 최단 거리 (2178 미로 탐색과 같은 원리, 격자 대신 1차원)
# - dist를 -1로 채워 "아직 안 간 점"을 표시하고, 처음 도착할 때 dist[다음] = dist[지금] + 1
# - K를 꺼내는 순간 최단 시간이 확정되므로 바로 멈춘다.

from collections import deque

N, K = map(int, input().split())

mmax = 100001
dist = [-1] * mmax
dist[N] = 0

q = deque()
q.append(N)

while q:
    x = q.popleft()
    if x == K:
        break

    for nx in (x - 1, x + 1, x * 2):
        if nx < 0 or nx > mmax - 1: continue
        if dist[nx] != -1: continue
        dist[nx] = dist[x] + 1
        q.append(nx)

print(dist[K])

# 배운 점
# - 이번에는 다음 위치를 nx로 이름 붙였다. (2667~2178에서 짚은 이름 문제 해결!)
# - 시작점 dist를 0으로 두고 나머지를 -1로 채워서, 0초(N == K)와 "아직 안 감"을 구분했다. 잘한 부분!
# - K에 도착하면 바로 break해서 2178에서 짚은 "도착 후에도 계속 도는 문제"도 고쳤다.
# - 범위를 0~100000으로 막은 것이 중요하다. 범위가 없으면 2배 이동으로 값이 끝없이 커진다.
#   K 최대가 100000이므로 그보다 큰 점에 갔다가 돌아오는 경로는 최단이 될 수 없다.
# - BFS는 격자가 아니어도 "상태(위치) + 비용이 모두 같은 이동"이면 최단 거리에 쓸 수 있다.


# ------------------------------------------------------------
# [다른 풀이 1] N >= K는 계산으로 바로 + 빠른 입력
# - 뒤로 가는 방법은 x-1(걷기)뿐이므로 N >= K면 답은 N - K. BFS를 돌릴 필요가 없다.
# - N < K일 때만 BFS. 이동 후보의 범위를 K + 1까지로 줄일 수도 있지만,
#   K+1을 넘었다가 돌아오는 게 이득인 경우가 없다는 증명이 필요하므로 여기서는 100000을 그대로 쓴다.
# ------------------------------------------------------------
# import sys
# from collections import deque
#
# N, K = map(int, sys.stdin.readline().split())
#
# if N >= K:
#     print(N - K)
# else:
#     LIMIT = 100000
#     dist = [-1] * (LIMIT + 1)
#     dist[N] = 0
#     q = deque([N])
#     while dist[K] == -1:
#         x = q.popleft()
#         for nx in (x - 1, x + 1, x * 2):
#             if 0 <= nx <= LIMIT and dist[nx] == -1:
#                 dist[nx] = dist[x] + 1
#                 q.append(nx)
#     print(dist[K])


# ------------------------------------------------------------
# [다른 풀이 2] K에서 거꾸로 생각하기 (메모이제이션 재귀)
# - K까지의 최단 시간 f(K)를 K 쪽에서 거꾸로 구한다.
#   · K <= N: 걸어서 뒤로만 가면 되므로 N - K
#   · K가 짝수: 걸어서 바로 가기(K - N) vs K/2까지 간 뒤 순간이동(f(K/2) + 1) 중 작은 값
#   · K가 홀수: 순간이동으로는 홀수에 바로 못 오므로 K-1이나 K+1에서 한 칸 걷기
# - 탐색하는 점이 K 근처의 몇십 개뿐이라 BFS보다 훨씬 적게 계산한다.
# - N = 0일 때 f(1)이 f(0)과 f(2)를 부르고 f(2)가 다시 f(1)을 불러 끝나지 않으므로, K == 1을 따로 처리한다.
# ------------------------------------------------------------
# from functools import lru_cache
#
# N, K = map(int, input().split())
#
# @lru_cache(maxsize=None)
# def f(k):
#     if k <= N:
#         return N - k
#     if k == 1:              # 여기까지 왔으면 N == 0
#         return 1
#     if k % 2 == 0:
#         return min(k - N, f(k // 2) + 1)
#     return min(f(k - 1), f(k + 1)) + 1
#
# print(f(K))

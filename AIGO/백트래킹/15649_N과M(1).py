# https://www.acmicpc.net/problem/15649
# 풀이 아이디어
# - 1~N 중 중복 없이 M개를 순서 있게 고르는 순열을 모두 출력한다. (백트래킹)
# - level = 지금 채울 자리, path = 지금까지 고른 수열
# - used[i]로 이미 고른 수를 표시해서 건너뛰고,
#   재귀에서 돌아오면 used[i] = 0으로 되돌려 다른 경우에서 다시 쓸 수 있게 한다. (원상 복구)
# - 1부터 차례로 고르므로 출력은 자동으로 사전 순이 된다.

N, M = map(int, input().split())

path = [0] * M
used = [0] * (N + 1)

def seq(level):
    if level == M:
        print(*path)
        return

    for i in range(1, N+1):
        if used[i] == 1: continue
        used[i] = 1
        path[level] = i
        seq(level + 1)
        used[i] = 0

seq(0)

# 배운 점
# - path[level] = i 는 다음에 같은 자리에 덮어쓰므로 따로 지우지 않아도 되지만,
#   used[i]는 꼭 0으로 되돌려야 한다. 이게 백트래킹의 핵심이다.
# - 2798 블랙잭은 조합(start 인덱스로 앞 수를 다시 안 봄),
#   이 문제는 순열(매번 1부터 보고 used로 중복만 막음)이다.


# ------------------------------------------------------------
# [다른 풀이 1] itertools.permutations
# - "N개 중 M개를 순서 있게 고르기"가 바로 순열이다.
# - 1~N을 오름차순으로 넣으면 결과도 사전 순으로 나온다.
# ------------------------------------------------------------
# from itertools import permutations
#
# N, M = map(int, input().split())
#
# print('\n'.join(' '.join(map(str, p)) for p in permutations(range(1, N + 1), M)))


# ------------------------------------------------------------
# [다른 풀이 2] 결과를 모아서 한 번에 출력
# - 최대 8개 중 8개를 고르면 40,320줄을 출력한다.
#   print를 4만 번 부르는 대신 리스트에 모아 '\n'.join으로 한 번에 출력하면 빠르다.
# - path를 append/pop으로 늘렸다 줄이면 used 대신 `i in path`로 중복을 확인할 수 있다.
#   (path 길이가 최대 8이라 in 검사도 충분히 빠르다)
# ------------------------------------------------------------
# N, M = map(int, input().split())
#
# path = []
# out = []
#
# def dfs():
#     if len(path) == M:
#         out.append(' '.join(map(str, path)))
#         return
#     for i in range(1, N + 1):
#         if i in path:
#             continue
#         path.append(i)
#         dfs()
#         path.pop()
#
# dfs()
# print('\n'.join(out))

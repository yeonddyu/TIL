# https://www.acmicpc.net/problem/11659
# 풀이 아이디어
# - ssum[k] = 앞에서부터 k개를 더한 값(누적 합)을 미리 만들어 둔다. ssum[0] = 0
# - i번째부터 j번째까지의 합 = ssum[j] - ssum[i - 1]
#   (1~j까지의 합에서 1~(i-1)까지의 합을 빼면 i~j만 남는다)
# - 질문마다 직접 더하면 O(N)씩 걸리지만, 누적 합을 쓰면 질문 하나에 O(1)이다.
#   → 전체 O(N + M)

N, M = map(int, input().split())
nums = list(map(int, input().split()))

ssum = [0] * (N + 1)
for k in range(1, N + 1):
    ssum[k] = ssum[k - 1] + nums[k - 1]

for _ in range(M):
    i, j = map(int, input().split())
    print(ssum[j] - ssum[i - 1])

# 배운 점
# - ssum을 N + 1칸으로 만들고 ssum[0] = 0을 두면, i = 1일 때도 ssum[i - 1]이 0이라 따로 처리할 필요가 없다.
# - N, M이 최대 100,000이라 input()과 print()를 10만 번씩 부르면 느리다.
#   알고리즘은 맞아도 입출력 때문에 시간 초과가 날 수 있으니 sys.stdin.readline과 '\n'.join을 쓰자.


# ------------------------------------------------------------
# [다른 풀이 1] 빠른 입출력
# - 알고리즘은 같고 입출력만 바꿨다.
# - sys.stdin.readline으로 한 줄씩 빠르게 읽고, 답은 리스트에 모아 마지막에 한 번만 출력한다.
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N, M = map(int, input().split())
# nums = list(map(int, input().split()))
#
# ssum = [0] * (N + 1)
# for k in range(1, N + 1):
#     ssum[k] = ssum[k - 1] + nums[k - 1]
#
# out = []
# for _ in range(M):
#     i, j = map(int, input().split())
#     out.append(ssum[j] - ssum[i - 1])
# print('\n'.join(map(str, out)))


# ------------------------------------------------------------
# [다른 풀이 2] itertools.accumulate + 입력 한 번에 읽기
# - accumulate는 누적 합을 바로 만들어 준다. initial=0이면 맨 앞에 0이 붙어 ssum과 같은 모양이 된다.
# - sys.stdin.buffer.read().split()으로 입력 전체를 한 번에 읽어 숫자 목록으로 만든다.
#   질문 부분은 [i1, j1, i2, j2, ...]처럼 이어져 있으므로 두 칸씩 끊어서 쓴다.
# ------------------------------------------------------------
# import sys
# from itertools import accumulate
#
# data = sys.stdin.buffer.read().split()
# N, M = int(data[0]), int(data[1])
# ssum = list(accumulate(map(int, data[2:2 + N]), initial=0))
#
# q = list(map(int, data[2 + N:]))
# print('\n'.join(str(ssum[j] - ssum[i - 1]) for i, j in zip(q[0::2], q[1::2])))

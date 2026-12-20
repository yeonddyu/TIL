# https://www.acmicpc.net/problem/1931
# 풀이 아이디어
# - 가장 빨리 끝나는 회의부터 고르면 남은 시간이 가장 많이 남으므로, 끝나는 시간 기준 그리디가 최대 개수가 된다.
# - 끝나는 시간 오름차순, 같으면 시작 시간 오름차순으로 정렬한다.
#   (시작 = 끝인 회의 때문에 필요. 예: (2, 2), (1, 2) 순서로 두면 (2, 2)를 먼저 골라 last = 2가 되고 (1, 2)를 놓친다 → 1개, 정답 2개)
# - 정렬된 순서대로 보면서 시작 시간이 마지막으로 고른 회의의 끝 시간(last) 이상이면 고른다.
#   (끝나자마자 바로 시작 가능하므로 > 가 아니라 >=)

N = int(input())
arr = []
for _ in range(N):
    start, end = map(int, input().split())
    arr.append((start, end))

arr.sort(key=lambda x: (x[1], x[0]))

cnt = 0
last = 0

for s, e in arr:
    if s >= last:
        cnt += 1
        last = e

print(cnt)


# ------------------------------------------------------------
# [다른 풀이 1] (끝, 시작) 순서로 저장해서 lambda 없이 정렬 + 빠른 입력
# - 튜플은 첫 번째 값, 같으면 두 번째 값 순서로 정렬되므로 (끝, 시작)으로 넣으면 sort()만으로 같은 정렬이 됨
# - 입력을 한 번에 읽어 split()하면 10만 줄 입력이 더 빠름
# ------------------------------------------------------------
# import sys
#
# data = sys.stdin.read().split()
# N = int(data[0])
# meetings = sorted((int(data[i + 1]), int(data[i])) for i in range(1, 2 * N, 2))
#
# cnt = 0
# last = 0
# for e, s in meetings:
#     if s >= last:
#         cnt += 1
#         last = e
#
# print(cnt)


# ------------------------------------------------------------
# [다른 풀이 2] 거꾸로 보는 그리디: 가장 늦게 시작하는 회의부터 고르기
# - 시간을 뒤집으면 "늦게 시작하는 회의"가 "빨리 끝나는 회의"와 같은 역할 → 개수도 같다.
# - 시작 시간 내림차순, 같으면 끝 시간 내림차순으로 정렬하고,
#   끝 시간이 마지막으로 고른 회의의 시작 시간(first) 이하이면 고른다.
# - 그리디는 "무엇을 기준으로 정렬하느냐"가 핵심이라는 걸 보여 주는 풀이
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# arr = [tuple(map(int, input().split())) for _ in range(N)]
# arr.sort(key=lambda x: (-x[0], -x[1]))
#
# cnt = 0
# first = float('inf')
# for s, e in arr:
#     if e <= first:
#         cnt += 1
#         first = s
#
# print(cnt)

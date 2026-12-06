# https://www.acmicpc.net/problem/1764
# 풀이 아이디어
# - 듣도 못한 사람(N명) 중에 보도 못한 사람(M명)과 겹치는 이름을 찾는 문제
# - 듣도 못한 사람을 set에 넣어 두면, 보도 못한 사람 이름마다 `in` 검사가 바로 끝남
# - 출력은 사전 순 → 찾은 이름을 sort()

N, M = map(int, input().split())
names = []
for _ in range(N + M):
    name = input()
    names.append(name)

first = set(names[:N])

answer = []
for n in names[N:]:
    if n in first:
        answer.append(n)

answer.sort()
print(len(answer))
for a in answer:
    print(a)


# ------------------------------------------------------------
# [다른 풀이] 집합의 교집합 (&)
# - 두 명단을 각각 set으로 만든 뒤 & 로 겹치는 이름만 남김
#   (A & B 는 A.intersection(B) 와 같음)
# - sorted()는 set을 넣어도 정렬된 리스트를 돌려준다
# - 문제에서 각 명단 안에는 중복 이름이 없다고 했으므로 set으로 바꿔도 빠지는 이름이 없다
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N, M = map(int, input().split())
# unheard = {input().strip() for _ in range(N)}
# unseen = {input().strip() for _ in range(M)}
#
# answer = sorted(unheard & unseen)
# print(len(answer))
# print('\n'.join(answer))

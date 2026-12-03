# https://www.acmicpc.net/problem/2164
# 풀이 아이디어
# - 맨 위에서 버리고(앞에서 빼기), 맨 위 카드를 맨 아래로(앞에서 빼서 뒤에 넣기) → 큐
# - 파이썬 리스트의 pop(0)은 뒤의 원소를 전부 한 칸씩 당겨야 해서 느리다 (O(N))
# - collections.deque는 양쪽 끝에서 넣고 빼는 게 바로 끝난다 (O(1))
#   → popleft(): 맨 앞에서 빼기, append(): 맨 뒤에 넣기

from collections import deque

N = int(input())
cards = deque(range(1, N + 1))

while len(cards) > 1:
    cards.popleft()
    sec = cards.popleft()
    cards.append(sec)

print(cards[0])


# ------------------------------------------------------------
# [다른 풀이 1] deque.rotate 사용
# - rotate(-1): 맨 앞 원소를 맨 뒤로 보냄 (왼쪽으로 한 칸 회전)
# - popleft() + append(popleft())를 한 줄로 줄인 것
# ------------------------------------------------------------
# from collections import deque
#
# N = int(input())
# cards = deque(range(1, N + 1))
#
# while len(cards) > 1:
#     cards.popleft()
#     cards.rotate(-1)
#
# print(cards[0])


# ------------------------------------------------------------
# [다른 풀이 2] 규칙 찾기 (수학)
# - N = 1~16 결과: 1, 2, 2, 4, 2, 4, 6, 8, 2, 4, 6, 8, 10, 12, 14, 16
# - N이 2의 거듭제곱이면 답은 N
# - 아니면, N보다 작은 가장 큰 2의 거듭제곱을 p라고 할 때 답은 2 * (N - p)
# - 반복 없이 바로 계산 (큐 개념 연습용으로는 위 풀이가 더 중요)
# ------------------------------------------------------------
# N = int(input())
#
# p = 1
# while p * 2 <= N:
#     p *= 2
#
# print(N if p == N else 2 * (N - p))

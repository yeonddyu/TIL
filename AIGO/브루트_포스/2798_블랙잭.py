# https://www.acmicpc.net/problem/2798
# 풀이 아이디어
# - N장 중 3장을 고르는 모든 조합을 재귀(백트래킹)로 만든다.
# - level = 지금까지 고른 카드 수, start = 다음에 고를 수 있는 첫 인덱스
#   → i + 1부터 넘겨서 같은 조합을 순서만 바꿔 다시 세지 않는다. (조합 C(N, 3))
# - 3장을 다 고르면 합이 M 이하이면서 지금까지 최댓값보다 크면 갱신한다.

N, M = map(int, input().split())
cards = list(map(int, input().split()))

mmax = -21e8
def blackjack(level, start, ssum):
    global mmax

    if level == 3:
        if ssum <= M and ssum > mmax:
            mmax = ssum
        return

    for i in range(start, N):
        blackjack(level+1, i + 1, ssum + cards[i])

blackjack(0, 0, 0)
print(mmax)

# 배운 점
# - -21e8은 float라서, 조건을 만족하는 조합이 하나도 없으면 -2100000000.0이 출력된다.
#   이 문제는 답이 항상 있어서 괜찮지만, 초깃값은 0(카드는 양수)이나 -1처럼 int로 두는 습관이 안전하다.
# - 카드가 모두 양수라서 중간 합이 이미 M을 넘으면 더 볼 필요가 없다. (가지치기)
#   if ssum > M: return  을 맨 위에 넣으면 불필요한 탐색이 줄어든다.


# ------------------------------------------------------------
# [다른 풀이 1] itertools.combinations
# - "N개 중 3개 고르기"를 라이브러리가 대신 만들어 준다.
# - 재귀·global 없이 한 줄로 끝나고, 실수할 곳이 거의 없다.
# ------------------------------------------------------------
# from itertools import combinations
#
# N, M = map(int, input().split())
# cards = list(map(int, input().split()))
#
# print(max(s for s in map(sum, combinations(cards, 3)) if s <= M))


# ------------------------------------------------------------
# [다른 풀이 2] 3중 for문 (브루트 포스 정석)
# - i < j < k 가 되도록 범위를 잡으면 조합을 정확히 한 번씩만 본다.
# - 합이 M과 같으면 더 좋은 답이 없으므로 바로 끝낼 수 있다.
# ------------------------------------------------------------
# N, M = map(int, input().split())
# cards = list(map(int, input().split()))
#
# best = 0
# for i in range(N):
#     for j in range(i + 1, N):
#         for k in range(j + 1, N):
#             s = cards[i] + cards[j] + cards[k]
#             if best < s <= M:
#                 best = s
# print(best)


# ------------------------------------------------------------
# [다른 풀이 3] 정렬 + 투 포인터  O(N^2)
# - 첫 카드를 고정하고, 나머지 두 장은 정렬된 배열 양 끝에서 좁혀 온다.
#   합이 M보다 크면 오른쪽을 줄이고, M 이하면 답을 갱신하고 왼쪽을 늘린다.
# - N ≤ 100이라 O(N^3)도 충분하지만, N이 커지면(예: 5000) 이 방법이 필요하다.
# ------------------------------------------------------------
# N, M = map(int, input().split())
# cards = sorted(map(int, input().split()))
#
# best = 0
# for i in range(N - 2):
#     lo, hi = i + 1, N - 1
#     while lo < hi:
#         s = cards[i] + cards[lo] + cards[hi]
#         if s > M:
#             hi -= 1
#         else:
#             best = max(best, s)
#             lo += 1
# print(best)

# https://www.acmicpc.net/problem/1181
# 풀이 아이디어
# - 입력받으면서 이미 있는 단어는 넣지 않아 중복 제거
# - sort(key=lambda x: (len(x), x)): 튜플로 여러 기준 정렬
#   → 1순위 길이, 길이가 같으면 2순위 단어 자체(사전 순)

N = int(input())
words = []
for _ in range(N):
    word = input()
    if word not in words:
        words.append(word)

words.sort(key=lambda x: (len(x), x))

for w in words:
    print(w)


# ------------------------------------------------------------
# [다른 풀이] set으로 중복 제거 + sorted
# - 리스트에서 `in`은 처음부터 끝까지 하나씩 비교해서 단어가 많으면 느리다 (O(N))
# - set은 중복을 자동으로 없애고, `in` 검사도 거의 바로 끝난다 (O(1))
# - set은 순서가 없지만, 어차피 마지막에 정렬하므로 상관없다
# - 입력이 많으므로 sys.stdin.readline 사용 (줄바꿈은 strip()으로 제거)
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# words = set(input().strip() for _ in range(N))
#
# for w in sorted(words, key=lambda x: (len(x), x)):
#     print(w)

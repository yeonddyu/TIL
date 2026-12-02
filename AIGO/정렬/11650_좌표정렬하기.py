# https://www.acmicpc.net/problem/11650
# 풀이 아이디어
# - (x, y) 튜플로 저장하면 sort()가 알아서 x 먼저, x가 같으면 y 순으로 정렬한다
#   → 튜플은 앞 원소부터 차례로 비교하기 때문에 key를 따로 줄 필요가 없다

N = int(input())

xy = []

for _ in range(N):
    x, y = map(int, input().split())
    xy.append((x, y))

xy.sort()
for xx, yy in xy:
    print(xx, yy)


# ------------------------------------------------------------
# [다른 풀이] 빠른 입출력
# - 점이 최대 10만 개라 입력·출력이 많다
# - 입력: sys.stdin.readline
# - 출력: print를 10만 번 부르는 대신, 결과를 문자열 하나로 합쳐서 한 번에 출력
#   '\n'.join(리스트): 리스트의 문자열들을 줄바꿈으로 이어 붙임
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# xy = [tuple(map(int, input().split())) for _ in range(N)]
# xy.sort()
#
# print('\n'.join(f'{x} {y}' for x, y in xy))

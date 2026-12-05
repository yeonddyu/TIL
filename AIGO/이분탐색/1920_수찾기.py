# https://www.acmicpc.net/problem/1920
# 풀이 아이디어
# - N개 안에 각 수가 있는지 M번 확인해야 함 (N, M 최대 10만)
# - 리스트에서 `in`은 처음부터 하나씩 비교 → 한 번에 최대 N번 → 전체 N × M = 100억 번 → 시간 초과
# - set은 해시로 저장해서 `in` 검사가 거의 바로 끝남 (O(1)) → 전체 약 M번

# [처음 풀이] 시간 초과 — 리스트에서 in 검사
# N = int(input())
# arr_N = list(map(int, input().split()))
# M = int(input())
# arr_M = list(map(int, input().split()))
#
# for m in arr_M:
#     if m in arr_N:
#         print(1)
#     else:
#         print(0)


# [최종 풀이] set으로 바꿔서 통과
N = int(input())
set_N = set(map(int, input().split()))
M = int(input())
arr_M = list(map(int, input().split()))

for m in arr_M:
    if m in set_N:
        print(1)
    else:
        print(0)


# ------------------------------------------------------------
# [다른 풀이] 이분 탐색 (이 문제가 속한 단계의 핵심 개념)
# - 정렬된 리스트에서 가운데 값과 비교해 찾는 범위를 절반씩 줄임
#   → 10만 개여도 약 17번만 비교하면 됨 (O(log N))
# - 정렬 한 번 O(N log N) + 찾기 M번 O(M log N)
# - set이 더 간단하지만, "범위 안의 개수 세기"처럼 순서가 필요한 문제는 이분 탐색으로만 풀 수 있다
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# def binary_search(arr, target):
#     left, right = 0, len(arr) - 1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == target:
#             return 1
#         elif arr[mid] < target:
#             left = mid + 1      # 찾는 값이 더 크면 오른쪽 절반
#         else:
#             right = mid - 1     # 찾는 값이 더 작으면 왼쪽 절반
#     return 0
#
# N = int(input())
# arr_N = sorted(map(int, input().split()))
# M = int(input())
# arr_M = list(map(int, input().split()))
#
# print('\n'.join(str(binary_search(arr_N, m)) for m in arr_M))

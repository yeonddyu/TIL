# https://www.acmicpc.net/problem/1966
# 풀이 아이디어
# - 문서마다 (처음 위치, 중요도)를 튜플로 묶어 deque에 넣는다.
#   → 중요도가 같은 문서가 여러 개여도 처음 위치(idx)로 내가 찾는 문서를 구분할 수 있다.
# - 맨 앞 문서를 꺼내서, 남은 문서 중 더 중요한 게 있으면 맨 뒤로 보내고
#   없으면 인쇄한다(cnt += 1).
# - 인쇄한 문서의 idx가 M이면 그때의 cnt가 답이다.

from collections import deque


T = int(input())
for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    imp = list(map(int, input().split()))

    q = deque()
    for i in range(N):
        q.append((i, imp[i]))

    cnt = 0
    while q:
        idx, val = q.popleft()

        is_max = True
        for i, v in q:
            if v > val:
                is_max = False
                break

        if is_max:
            cnt += 1
            if idx == M:
                print(cnt)
                break
        else:
            q.append((idx, val))

# 배운 점
# - 문제 그대로 시뮬레이션했다. popleft / append가 O(1)인 deque를 써서 "맨 앞에서 빼고 맨 뒤에 넣기"가 빠르다.
# - for i, v in q 에서 i는 쓰지 않으므로 for _, v in q 로 쓰면 "안 쓰는 값"이라는 뜻이 드러난다.
#   test_case도 쓰지 않으므로 for _ in range(T) 로 충분하다.


# ------------------------------------------------------------
# [다른 풀이 1] any()로 "더 중요한 문서가 있나" 한 줄로 확인
# - is_max 플래그와 for/break를 any()가 대신한다. any는 True를 찾는 순간 멈춘다.
# - enumerate로 (위치, 중요도) 튜플을 한 번에 만든다.
# ------------------------------------------------------------
# from collections import deque
#
# T = int(input())
# for _ in range(T):
#     N, M = map(int, input().split())
#     q = deque(enumerate(map(int, input().split())))
#
#     cnt = 0
#     while q:
#         idx, val = q.popleft()
#         if any(v > val for _, v in q):
#             q.append((idx, val))
#         else:
#             cnt += 1
#             if idx == M:
#                 print(cnt)
#                 break


# ------------------------------------------------------------
# [다른 풀이 2] 중요도를 내림차순 정렬해 두고 "다음에 인쇄될 중요도"와 비교
# - 인쇄되는 순서는 항상 중요도가 큰 것부터다. 정렬한 목록에서 앞에서부터
#   하나씩 지워 가면, 지금 인쇄될 중요도가 order[printed]다.
# - 매번 남은 문서 전체를 훑지 않고 숫자 하나만 비교하므로,
#   N이 커질수록 원래 풀이보다 빠르다.
# - rotate(-1)은 맨 앞 원소를 맨 뒤로 보낸다. (popleft + append와 같음)
# ------------------------------------------------------------
# import sys
# from collections import deque
# input = sys.stdin.readline
#
# T = int(input())
# out = []
# for _ in range(T):
#     N, M = map(int, input().split())
#     pri = list(map(int, input().split()))
#     order = sorted(pri, reverse=True)
#
#     q = deque(range(N))   # 문서 위치만 넣고 중요도는 pri로 찾는다
#     printed = 0
#     while True:
#         if pri[q[0]] == order[printed]:
#             printed += 1
#             if q.popleft() == M:
#                 out.append(printed)
#                 break
#         else:
#             q.rotate(-1)
# print('\n'.join(map(str, out)))

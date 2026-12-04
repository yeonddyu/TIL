# https://www.acmicpc.net/problem/1874
# 풀이 아이디어
# - 1부터 오름차순으로만 push할 수 있으므로, 다음에 넣을 숫자를 num으로 기억
# - 만들어야 하는 수 i가 나오면, i가 스택에 들어갈 때까지 num을 push ('+')
# - 그다음 스택 맨 위가 i면 pop ('-')
# - 맨 위가 i가 아니면 → i는 이미 더 큰 수 밑에 깔려 있어서 꺼낼 방법이 없음 → NO
#
# 배운 점: 문제를 잘 읽자!!
# - 불가능하면 지금까지 만든 +, - 는 출력하지 않고 'NO' 한 줄만 출력해야 한다
#   → 바로 출력하지 말고 answer에 모아 두었다가 마지막에 한 번에 출력

n = int(input())

stack = []
answer = []
num = 1
flag = True

for _ in range(n):
    i = int(input())

    while num <= i:
        stack.append(num)
        answer.append('+')
        num += 1

    if len(stack) != 0 and stack[-1] == i:
        stack.pop()
        answer.append('-')
    else:
        flag = False
        break

if flag:
    for a in answer:
        print(a)
else:
    print('NO')


# ------------------------------------------------------------
# [다른 풀이] 빠른 입출력
# - n이 최대 10만이고 출력은 최대 20만 줄 (+ 10만 번, - 10만 번)
# - 입력: sys.stdin.readline
# - 출력: print를 20만 번 부르는 대신 '\n'.join()으로 한 번에 출력
# - if stack and stack[-1] == i: → 빈 리스트는 False라서 길이 확인을 줄여 쓸 수 있다
#   (and는 앞이 False면 뒤를 검사하지 않으므로 빈 스택에서 stack[-1] 에러가 나지 않음)
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# n = int(input())
# stack = []
# answer = []
# num = 1
#
# for _ in range(n):
#     i = int(input())
#     while num <= i:
#         stack.append(num)
#         answer.append('+')
#         num += 1
#
#     if stack and stack[-1] == i:
#         stack.pop()
#         answer.append('-')
#     else:
#         print('NO')
#         break
# else:
#     print('\n'.join(answer))

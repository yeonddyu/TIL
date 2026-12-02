# https://www.acmicpc.net/problem/10828
# 풀이 아이디어
# - 파이썬 리스트를 스택으로 사용: append()로 넣고, pop()으로 맨 뒤(가장 위)에서 꺼냄
# - 가장 위 값 확인은 stack[-1]
# - 비어 있을 때 pop()이나 stack[-1]을 하면 에러가 나므로 먼저 길이를 확인
# - push는 명령 뒤에 숫자가 붙어 있어서 split()으로 나눔

N = int(input())

stack = []

for _ in range(N):
    comm = input()

    if comm == 'pop':
        if len(stack) != 0:
            print(stack.pop())
        else:
            print(-1)

    elif comm == 'size':
        print(len(stack))

    elif comm == 'empty':
        if len(stack) != 0:
            print(0)
        else:
            print(1)

    elif comm == 'top':
        if len(stack) != 0:
            print(stack[-1])
        else:
            print(-1)

    else:
        c, x = comm.split()
        stack.append(int(x))


# ------------------------------------------------------------
# [다른 풀이] 빈 리스트는 False + 출력 모아서 한 번에
# - if stack: → 리스트가 비어 있으면 False, 하나라도 있으면 True
#   (len(stack) != 0 과 같은 뜻)
# - empty는 0/1을 조건식 하나로: int(not stack)
#   → 비어 있으면 not stack 이 True → int(True) = 1
# - 명령을 split()으로 먼저 나누면 push인지 cmd[0]으로 바로 확인 가능
# - 출력은 리스트에 모았다가 마지막에 한 번에 출력
# ------------------------------------------------------------
# import sys
# input = sys.stdin.readline
#
# N = int(input())
# stack = []
# result = []
#
# for _ in range(N):
#     cmd = input().split()
#
#     if cmd[0] == 'push':
#         stack.append(int(cmd[1]))
#     elif cmd[0] == 'pop':
#         result.append(stack.pop() if stack else -1)
#     elif cmd[0] == 'size':
#         result.append(len(stack))
#     elif cmd[0] == 'empty':
#         result.append(int(not stack))
#     elif cmd[0] == 'top':
#         result.append(stack[-1] if stack else -1)
#
# print('\n'.join(map(str, result)))

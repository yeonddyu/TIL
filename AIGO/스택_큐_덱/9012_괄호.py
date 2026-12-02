# https://www.acmicpc.net/problem/9012
# 풀이 아이디어
# - 여는 괄호 '('는 스택에 넣고, 닫는 괄호 ')'가 나오면 하나 꺼내서 짝을 맞춤
# - 닫는 괄호가 나왔는데 스택이 비어 있으면 → 짝이 없음 → NO (바로 break)
# - 끝까지 확인했는데 스택에 여는 괄호가 남아 있으면 → 닫히지 않음 → NO
# - 두 경우가 아니면 YES

T = int(input())
for _ in range(T):
    PS = list(input())
    flag = True
    stack = []
    for ps in PS:
        if ps == '(':
            stack.append(ps)
        else:
            if len(stack) == 0:
                flag = False
                break
            stack.pop()

    if len(stack) != 0:
        flag = False

    if flag:
        print('YES')
    else:
        print('NO')


# ------------------------------------------------------------
# [다른 풀이] 스택 대신 숫자 하나로 세기
# - 괄호 종류가 '()' 한 가지뿐이라서, 스택에 실제로 무엇이 들어 있는지는 중요하지 않고
#   "아직 안 닫힌 여는 괄호가 몇 개인지"만 알면 된다
# - '(' 이면 +1, ')' 이면 -1
# - 중간에 음수가 되면 → 짝 없는 닫는 괄호 → NO
# - 끝났을 때 0이 아니면 → 안 닫힌 괄호가 남음 → NO
# - 문자열은 그대로 반복할 수 있어서 list()로 바꾸지 않아도 된다
# ------------------------------------------------------------
# T = int(input())
# for _ in range(T):
#     count = 0
#     for ch in input():
#         if ch == '(':
#             count += 1
#         else:
#             count -= 1
#         if count < 0:
#             break
#
#     print('YES' if count == 0 else 'NO')

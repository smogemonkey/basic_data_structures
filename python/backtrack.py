#in ra cac permutation co do dai = 3
#111 000 001 011 010 

# ans = [0 for i in range(3)]
# for i in range(0, 2):
#     ans[0] = i
#     for j in range(0, 2):
#         ans[1] = j
#         for k in range(0, 2):
#             ans[2] = k
#             print(*ans)

NUM = 6
x = [0 for i in range(NUM)]
visited = [False for i in range(NUM)]
def Try(k):
    for i in range(1, NUM):
        if not visited[i]:
            x[k] = i
            visited[i] =  True
            if k == NUM - 1:
                print(*x[1:])
            else:
                Try(k+1)
            visited[i] = False

Try(1)

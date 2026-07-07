import random as ra

x = int(input())
y = int(input())

# a = x // 10

for _ in range(y):
    rp = ra.randint(1,x)
    rx1 = x - rp
    rx2 = abs(1 - rp)
    print(f"<!{'-' * (rx2)}*{'-' * (rx1)}!>")
    
    
    
    
#     if rpp == 2:
#         print(f"<!*{'-' * (rpp)}!>")
#     elif rpp == 1:
#         print(f"<!{'-' * (rpp)}*{'-' * (rpp)}!>")
#     else:
#         print(f"<!{'-' * (2)}*!>")

#     print(f"<!{'-' * (rp - 1)}*{'-' * (rp - 1)}!>") # + '*' * a , + '*' * x
    
# ra.seed(7)
# print(ra.random())
# ra.seed(7)
# print(round(ra.random() * 10,0))


    
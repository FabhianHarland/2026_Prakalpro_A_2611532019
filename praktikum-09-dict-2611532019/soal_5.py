n = int(input())
total = {}
for _ in range(n):
    name,nominal = input().split()
    total[name] = total.get(name,0) + int(nominal)
for name,t in total.items():
    print(f"{name}: {t}")
print(f"Total: {sum(total.values())}")

top = max(total, key=total.get)
print(f"Top contributor : {top} ({total[top]})")
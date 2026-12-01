all_ids  = input("All IDs: ").split()
sent = set(input().split())

print(f"submitted: {len(sent)} Students")
print(f"not submitted: {len(set(all_ids) - sent)} Students")

for n in  all_ids:
    if n not in sent:
        print(n)

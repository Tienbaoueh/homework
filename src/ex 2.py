# 2.Write a Python program that counts the number of times characters appear in a text paragraph and its appearing positions.
s = ("Keys views are set-like since their entries are unique and hashable. "
     "Items views also have set-like "
     "operations since the (key, value) pairs are unique and the keys are hashable. ")
stats = {}
for index, ký_tự in enumerate(s):
    if ký_tự not in stats:
        stats[ký_tự] = {'count': 1, 'positions': [index]}
    else:
        stats[ký_tự]['count'] += 1
        stats[ký_tự]['positions'].append(index)
print("Thống Kê Ký tự")
for ký_tự, dữ_liệu in stats.items():
    print(f"Ký tự '{ký_tự}':")
    print(f"Xuất hiện: {dữ_liệu['count']} lần")
    print(f"Tại các vị trí: {dữ_liệu['positions']}")
    print("*" * 10)
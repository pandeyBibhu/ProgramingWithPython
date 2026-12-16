#range(start,stop,step)
# • start (optional). The starting integer of the sequence, inclusive. Defaults to 0.
# • stop (required). The ending integer of the sequence, exclusive (the sequence stops right before this number).
# • step (optional). The increment or decrement between each number. Defaults to 1 and cannot be 0
#Print list of range(stop)
print("===Print list of range 5===")
print(list(range(5)))
print("\n===Print list of range between(Start=Inclusive,Stop=Exclusive)======")
print(list(range(1,9)));

print("\n====print list of range(start,stop,step=increment/decrement====)")
print(list(range(1,9,2)))
print(list(range(9,-1,-1)))
print(list(range(9,-1,-2)))
print(list(range(1,9,-1)))

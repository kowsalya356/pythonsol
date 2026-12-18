SetA = {10, 20, 30, 40}
SetB = {30, 40, 50, 60}
print("add:", SetA.add(70))
print("update:", SetA.update([80, 90]))
print("set A:", SetA)
#display the number of elements
print("length:", len(SetA))
#remove 20 using remove
print("remove:", SetA.remove(20))
#handle exception when removing 100
print("discard:", SetA.discard(100))
#create a copy
b = SetA.copy()
#remove elemnet
print("pop:",b.pop())
print("backup:", b)
#union,intersection,difference,symmetric difference
print("union:", SetA | SetB)
print("intersection:", SetA & SetB)
print("difference:", SetA - SetB)
print("Symmetric difference:", SetA ^ SetB)
print("subset:", SetA.issubset(SetB))
print("superset:", SetA.issuperset(SetB))
print("disjoint:", SetA.isdisjoint(SetB))
SetA.clear()
print("Clear Set:", SetA)
print("Length:", len(SetA))
print("Backup:", b)
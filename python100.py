class MyObject:
 def __init__(self, value):
  self.value = value
 def __lt__(self, other):
  if not isinstance(other, MyObject):
   raise TypeError("Comparison must be between two MyObject instances.")
  return self.value < other.value
 def __eq__(self, other):
  if not isinstance(other, MyObject):
   raise TypeError("Comparison must be between two MyObject instances.")
  return self.value == other.value
ob1 = MyObject(3)
ob2 = MyObject(4)
ob3 = MyObject(4)
ob4 = MyObject(7)
print(f"ob1 < ob2: {ob1 < ob2}")
print(f"ob2 < ob1: {ob2 < ob1}")
print(f"ob2 == ob3: {ob2 == ob3}")
print(f"ob2 == ob1: {ob2 == ob1}")
try:
 print(f"ob2 < 7: {ob2 < 7}")
except TypeError as e:
 print(f"Caught expected TypeError: {e}")
try:
 print(f"ob1 < 5: {ob1 < 5}")
except TypeError as e:
 print(f"Caught expected TypeError: {e}")
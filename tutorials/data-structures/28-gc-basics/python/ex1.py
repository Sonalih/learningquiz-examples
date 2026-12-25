import gc, weakref

gc.disable()                                     # so the demo shows exactly what each mechanism does

class Obj:
    def __init__(self, name):
        self.name, self.other = name, None

a = Obj("a")
alive = weakref.ref(a)                           # a weak reference does not keep the object alive
del a                                            # reference count drops to 0: freed immediately
print("plain object freed at once:", alive() is None)

x, y = Obj("x"), Obj("y")
x.other, y.other = y, x                          # a reference cycle
cycle = weakref.ref(x)
del x, y                                         # counts stay at 1 each, so refcounting cannot free them
print("cycle still alive after del:", cycle() is not None)
gc.collect()                                     # the cycle detector finds and frees them
print("cycle freed after gc.collect():", cycle() is None)

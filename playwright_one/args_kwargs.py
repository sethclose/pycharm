def add(*args):
    print(f"{args=} {type(args)=} {args[0]=}")
    total = 0
    for arg in args:
        total += arg
    print(total)
add(1,2,3,4,5,6)

def calc(n=2, **kwargs):
    print(f"{kwargs=} {type(kwargs)=} {n=} {len(kwargs)=}")
    n += kwargs["add"]
    n *= kwargs["multiply"]
    return n
print(f"{calc(add=3, multiply=5)}")

class Car:
    def __init__(self, **kwargs):
        self.value = kwargs["value"]
        self.make = kwargs["make"]

        try:
            self.model = kwargs["model"]
        except KeyError:
            self.model = "Generic"
        else:
            self.model = "ERROR"

        self.other = kwargs.get("other")
        if self.other is None:
            self.other = "NONE"


car = Car(value=30_0000, make="Mercedes")
print(f"{car.value =  }")
print(f"{car.make  = }")
print(f"{car.model = }")
print(f"{car.other = }")
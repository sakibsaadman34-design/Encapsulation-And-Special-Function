class MyClass:

    __private_var = 27;

    def __privMeth(self):
        print("I am inside class MyClass.")

    def hello(self):
        print(f"Private Variable value is: {MyClass.__private_var}")

foo = MyClass()
foo.hello()
foo.__privMeth()
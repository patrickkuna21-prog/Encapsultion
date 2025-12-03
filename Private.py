class Myclass:
    __private_var = 12
    def __private_method(self):
        print("I'm inside Myclass")
    def hello(self):
        print("Private variable:",Myclass.__private_var)
foo = Myclass()
foo.hello()
foo.__private_var

from package1.module1 import Module1
from package1.module2 import Module2

class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}!"

def main():
    user_name = input("What's your name? ")
    greeter = Greeter(user_name)  # 创建对象
    print(greeter.greet())        # 调用对象方法
    mod1 = Module1("name1")
    mod2 = Module2("name2")
    print(mod1.run())


if __name__ == "__main__":
    main()
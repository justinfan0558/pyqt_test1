class Module2:
    def __init__(self, value):
        self.value = value

    def calculate(self):
        result = self.value * 2
        print(f"Module2 计算结果: {result}")
        return result


# 可选：模块级的函数
def utils_function():
    return "这是 Module2 的工具函数"
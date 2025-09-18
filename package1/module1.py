class Module1:
    def __init__(self, name):
        self.name = name

    def run(self):
        print(f"Module1 正在执行 - 名称: {self.name}")
        return f"{self.name} 处理完成"


# 可选：模块级的函数
def helper_function():
    return "这是 Module1 的辅助函数"
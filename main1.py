#
# from package1.module1 import Module1
# from package1.module2 import Module2
#
# class Greeter:
#     def __init__(self, name):
#         self.name = name
#
#     def greet(self):
#         return f"Hello, {self.name}!"
#
# def main():
#     user_name = input("What's your name? ")
#     greeter = Greeter(user_name)  # 创建对象
#     print(greeter.greet())        # 调用对象方法
#     mod1 = Module1("name1")
#     mod2 = Module2("name2")
#     print(mod1.run())
#
#
# if __name__ == "__main__":
#     main()

import sys
from PyQt5 import QtWidgets
from test1 import Ui_MainWindow   # 导入你生成的 UI 类

class MyMainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)   # 这里调用 UI 的 setup 方法

        # 在这里加自己的逻辑
        self.pushButton.clicked.connect(self.on_button_click)

    def on_button_click(self):
        text = self.textEdit.toPlainText()
        self.statusbar.showMessage(f"你输入了: {text}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MyMainWindow()
    window.show()
    sys.exit(app.exec_())

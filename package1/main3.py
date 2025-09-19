from PyQt5 import QtCore, QtWidgets
import asyncio
from qasync import QEventLoop, asyncSlot  # 需要安装: pip install qasync

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("Async PyQt5 Example")
        self.resize(400, 200)
        
        # 创建按钮
        self.button = QtWidgets.QPushButton("开始下载", self)
        self.button.clicked.connect(self.on_button_clicked)
        
        # 进度条
        self.progress = QtWidgets.QProgressBar(self)
        self.progress.setRange(0, 100)
        
        # 布局
        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.button)
        layout.addWidget(self.progress)
        
        container = QtWidgets.QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
    
    @asyncSlot()  # 使用qasync的装饰器
    async def on_button_clicked(self):
        self.button.setEnabled(False)
        try:
            # 模拟下载多个文件
            urls = [
                "https://example.com/file1",
                "https://example.com/file2",
                "https://example.com/file3"
            ]
            
            for i, url in enumerate(urls, 1):
                self.progress.setValue(0)
                try:
                    await self.download_file(url, i, len(urls))
                except Exception as e:
                    print(f"下载 {url} 失败: {e}")
                    continue
        
        finally:
            self.button.setEnabled(True)
            self.progress.setValue(100)
    
    async def download_file(self, url, current, total):
        """模拟文件下载"""
        self.statusBar().showMessage(f"正在下载 {current}/{total}: {url}")
        
        for progress in range(0, 101, 10):
            # 模拟下载延迟
            await asyncio.sleep(0.5)
            
            # 更新进度
            self.progress.setValue(progress)
            self.statusBar().showMessage(
                f"正在下载 {current}/{total}: {progress}%"
            )

def main():
    app = QtWidgets.QApplication([])
    
    # 创建事件循环
    loop = QEventLoop(app)
    asyncio.set_event_loop(loop)
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    # 启动事件循环
    with loop:
        loop.run_forever()

if __name__ == "__main__":
    main()
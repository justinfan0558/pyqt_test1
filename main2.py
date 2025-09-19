import sys
import time
import random
from PyQt5.QtCore import QThread, pyqtSignal, QObject, QCoreApplication

# 工作线程1 - 数据生产者
class ProducerThread(QThread):
    # 定义信号，用于发送数据
    data_ready = pyqtSignal(int, str)  # 进度百分比, 任务描述
    
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.is_running = True
    
    def run(self):
        print(f"[{self.name}] 生产者线程启动")
        try:
            for i in range(1, 11):
                if not self.is_running:
                    break
                    
                # 模拟工作
                time.sleep(random.uniform(0.1, 0.5))
                
                # 生成一些数据
                progress = i * 10
                task_desc = f"任务 {i}: 数据已生成"
                
                # 发出信号（包含进度和描述）
                self.data_ready.emit(progress, task_desc)
                print(f"[{self.name}] 生产数据: {progress}% - {task_desc}")
                
        except Exception as e:
            print(f"[{self.name}] 生产者错误: {str(e)}")
        
        print(f"[{self.name}] 生产者线程结束")
        self.finished.emit()
    
    def stop(self):
        self.is_running = False
        self.wait()

# 工作线程2 - 数据处理者
class ProcessorThread(QThread):
    # 定义信号，用于发送处理结果
    processing_complete = pyqtSignal(str)
    
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.tasks = []
        self.is_processing = False
        self.is_running = True
    
    def add_task(self, progress, description):
        """添加任务到处理队列"""
        self.tasks.append((progress, description))
        if not self.is_processing:
            self.start_processing()
    
    def start_processing(self):
        """开始处理队列中的任务"""
        if not self.is_processing and self.tasks:
            self.is_processing = True
            progress, description = self.tasks.pop(0)
            self.process_task(progress, description)
    
    def process_task(self, progress, description):
        """处理单个任务"""
        if not self.is_running:
            return
            
        print(f"[{self.name}] 开始处理: {progress}% - {description}")
        
        # 模拟处理时间
        time.sleep(random.uniform(0.2, 0.8))
        
        # 处理完成，发送结果
        result = f"处理完成: {description} (进度: {progress}%)"
        self.processing_complete.emit(result)
        print(f"[{self.name}] {result}")
        
        # 处理下一个任务
        if self.tasks:
            progress, description = self.tasks.pop(0)
            self.process_task(progress, description)
        else:
            self.is_processing = False
    
    def run(self):
        print(f"[{self.name}] 处理线程启动")
        # 这个线程由任务驱动，不需要在run中做具体工作
    
    def stop(self):
        self.is_running = False
        self.tasks.clear()
        self.wait()

# 管理器类，协调两个线程
class ThreadManager(QObject):
    def __init__(self):
        super().__init__()
        # 创建生产者线程
        self.producer = ProducerThread("生产者1")
        # 创建处理者线程
        self.processor = ProcessorThread("处理者1")
        
        # 连接信号
        self.producer.data_ready.connect(self.on_data_ready)
        self.processor.processing_complete.connect(self.on_processing_complete)
        
        # 启动线程
        self.producer.start()
        self.processor.start()
    
    def on_data_ready(self, progress, description):
        """当生产者产生数据时调用"""
        print(f"[管理器] 收到数据: {progress}% - {description}")
        # 将数据转发给处理者线程
        self.processor.add_task(progress, description)
    
    def on_processing_complete(self, result):
        """当处理完成时调用"""
        print(f"[管理器] 处理结果: {result}")
    
    def stop(self):
        """停止所有线程"""
        print("正在停止所有线程...")
        self.producer.stop()
        self.processor.stop()
        print("所有线程已停止")

def main():
    # 创建应用实例（不需要GUI）
    app = QCoreApplication(sys.argv)
    
    print("=== 开始演示线程间通信 ===")
    
    # 创建并启动线程管理器
    manager = ThreadManager()
    
    # 设置退出处理
    def shutdown():
        manager.stop()
        app.quit()
    
    # 5秒后自动关闭（实际应用中可能是由某个条件触发）
    from PyQt5.QtCore import QTimer
    QTimer.singleShot(5000, shutdown)
    
    # 启动事件循环
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
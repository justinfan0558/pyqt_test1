import sys
import time
import random
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtCore import QThread, pyqtSignal

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 400)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Create widgets
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(50, 50, 500, 200))
        self.textEdit.setReadOnly(True)
        
        self.startButton = QtWidgets.QPushButton("Start I/O Operation", self.centralwidget)
        self.startButton.setGeometry(QtCore.QRect(50, 270, 200, 30))
        
        self.clearButton = QtWidgets.QPushButton("Clear Log", self.centralwidget)
        self.clearButton.setGeometry(QtCore.QRect(350, 270, 200, 30))
        
        self.progressBar = QtWidgets.QProgressBar(self.centralwidget)
        self.progressBar.setGeometry(QtCore.QRect(50, 320, 500, 25))
        self.progressBar.setValue(0)
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)
        
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
    
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Multi-threaded I/O Example"))

class IOThread(QThread):
    update_log = pyqtSignal(str)
    update_progress = pyqtSignal(int)
    finished = pyqtSignal()
    
    def run(self):
        try:
            for i in range(1, 11):
                time.sleep(random.uniform(0.3, 0.8))
                
                progress = i * 10
                self.update_progress.emit(progress)
                
                self.update_log.emit(f"Processing item {i}/10...")
                
                if i % 3 == 0:
                    time.sleep(1)
                    self.update_log.emit(f"  - Completed I/O operation for item {i}")
            
            self.update_log.emit("All operations completed!")
            self.finished.emit()
            
        except Exception as e:
            self.update_log.emit(f"Error in thread: {str(e)}")

class MyMainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        
        self.startButton.clicked.connect(self.start_io_operation)
        self.clearButton.clicked.connect(self.clear_log)
        
        self.worker_thread = None
    
    def start_io_operation(self):
        self.startButton.setEnabled(False)
        
        self.progressBar.setValue(0)
        self.textEdit.clear()
        self.statusbar.showMessage("Starting I/O operations...")
        
        self.worker_thread = IOThread()
        
        self.worker_thread.update_log.connect(self.update_log)
        self.worker_thread.update_progress.connect(self.update_progress)
        self.worker_thread.finished.connect(self.on_io_finished)
        
        self.worker_thread.start()
    
    def update_log(self, message):
        self.textEdit.append(message)
        self.textEdit.verticalScrollBar().setValue(
            self.textEdit.verticalScrollBar().maximum()
        )
    
    def update_progress(self, value):
        self.progressBar.setValue(value)
    
    def on_io_finished(self):
        self.startButton.setEnabled(True)
        self.statusbar.showMessage("I/O operations completed!", 5000)
    
    def clear_log(self):
        self.textEdit.clear()
        self.progressBar.setValue(0)
    
    def closeEvent(self, event):
        if self.worker_thread and self.worker_thread.isRunning():
            self.worker_thread.quit()
            self.worker_thread.wait()
        event.accept()

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MyMainWindow()
    window.show()
    sys.exit(app.exec_())

# 导入 llc_window 中定义的 Ui_MainWindow 类
from llc_window import Ui_MainWindow

# 导入 PyQt6 相关模块
from PyQt6.QtWidgets import QApplication, QMainWindow

# 导入日志记录模块
import logging

def setup_logging():
    """配置日志记录"""
    try:
        # 创建一个日志记录器
        logger = logging.getLogger('llc_logger')
        logger.setLevel(logging.INFO)

        # 创建一个格式器
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

        # 创建一个文件处理器，并设置其级别为 INFO
        file_handler = logging.FileHandler('app.log', mode='a', encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)

        # 创建一个控制台处理器，并设置其级别为 INFO
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)

        # 将处理器添加到日志记录器
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

        return logger
    except Exception as e:
        print(f"日志配置失败: {e}")
        raise

logger = setup_logging()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # 连接按钮点击事件到外部函数，并传递 self 作为参数
        self.ui.pushButton.clicked.connect(lambda: on_pushButton_clicked(self))

        # 连接菜单栏 action 的单击事件到外部函数，并传递 self 作为参数
        self.ui.action.triggered.connect(lambda: on_action_plus_triggered(self))
        self.ui.action_2.triggered.connect(lambda: on_action_minus_triggered(self))

def on_pushButton_clicked(main_window):
    """处理按钮点击事件"""
    try:
        a_ui = main_window.ui  # 将 main_window.ui 赋值给一个变量，减少重复代码
        a_ui.groupBox.setTitle(" ")
        a_ui.groupBox.setTitle("下面是计算器")
        logger.info("按钮被点击了！")
    except Exception as e:
        logger.error(f"处理按钮点击事件时发生错误: {e}")

def on_action_plus_triggered(main_window):
    """处理加法操作的单击事件"""
    try:
        a_ui = main_window.ui  # 将 main_window.ui 赋值给一个变量，减少重复代码
        num1 = float(a_ui.lineEdit.text())
        num2 = float(a_ui.lineEdit_2.text())
        result = num1 + num2
        a_ui.label.setText("+")
        a_ui.lineEdit_3.setText(str(result))
        logger.info("加法操作完成")
    except ValueError:
        logger.error("输入无效，请输入数字")
    except Exception as e:
        logger.error(f"处理加法操作时发生错误: {e}")

def on_action_minus_triggered(main_window):
    """处理减法操作的单击事件"""
    try:
        a_ui = main_window.ui  # 将 main_window.ui 赋值给一个变量，减少重复代码
        num1 = float(a_ui.lineEdit.text())
        num2 = float(a_ui.lineEdit_2.text())
        result = num1 - num2
        a_ui.label.setText("-")
        a_ui.lineEdit_3.setText(str(result))
        logger.info("减法操作完成")
    except ValueError:
        logger.error("输入无效，请输入数字")
    except Exception as e:
        logger.error(f"处理减法操作时发生错误: {e}")

def main():
    # 初始化应用
    app = QApplication([])

    # 实例化主窗口
    window = MainWindow()

    # 显示窗口
    window.show()

    # 运行事件循环
    app.exec()

if __name__ == "__main__":
    main()
import signal
import sys

from PyQt6.QtWidgets import QApplication

from animation import Animation
from mascot import Mascot
from scheduler import Scheduler
from tasktray import TaskTray


def main():
    """
    アプリケーションのエントリーポイント
    """
    # アプリケーションを初期化する
    app = QApplication(sys.argv)
    # マスコットウィンドウを初期化する
    mascot = Mascot()
    # アニメーションを初期化する
    animation = Animation(mascot)
    # スケジューラを初期化する
    scheduler = Scheduler(mascot, animation)
    scheduler.set_config(work_time=25, break_time=5)
    scheduler.start_work_time()
    # タスクトレイアイコンを初期化する
    tasktray = TaskTray(app=app)
    tasktray.show()
    # Ctrl+Cでアプリケーションを終了できるようにする
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    # イベントループを開始する（アプリケーションを実行する）
    sys.exit(app.exec())


if __name__ == "__main__":
    """
    アプリケーションを開始する
    """
    main()

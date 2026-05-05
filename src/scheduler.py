from animation import Animation
from mascot import Mascot


class Scheduler:
    """
    スケジューラのクラス。
    """

    def __init__(self, mascot: Mascot, animation: Animation):
        """
        スケジューラを初期化する。
        """
        # TODO: マスコットとアニメーションを受け取る
        # TODO: タイマーを初期化する（作業時間と休憩時間の両方を管理する）
        pass

    def set_config(self, work_time: int, break_time: int):
        """
        作業時間と休憩時間を設定する。
        """
        # TODO: 作業時間と休憩時間を設定する
        pass

    def start_work_time(self):
        """
        作業時間を開始する。
        """
        # TODO: タイマーを開始する(作業時間を開始する)
        pass

    def stop_work_time(self):
        """
        作業時間を停止する。
        """
        # TODO: タイマーを停止する(作業時間を停止する)
        pass

    def start_break_time(self):
        """
        休憩時間を開始する。
        """
        # TODO: タイマーを開始する(休憩時間を開始する)
        # TODO: マスコットを表示する
        # TODO: マスコットのアニメーションを開始する
        pass

    def stop_break_time(self):
        """
        休憩時間を停止する。
        """
        # TODO: タイマーを停止する(休憩時間を停止する)
        # TODO: マスコットを非表示にする
        # TODO: マスコットのアニメーションを停止する
        pass

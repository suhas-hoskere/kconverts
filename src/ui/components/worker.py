from PyQt6.QtCore import QThread, pyqtSignal
from typing import Callable, Any


class TaskWorker(QThread):
    progress_updated = pyqtSignal(int, int, str)
    task_finished = pyqtSignal(bool, object, str)

    def __init__(self, target_fn: Callable, *args, **kwargs):
        super().__init__()
        self.target_fn = target_fn
        self.args = args
        self.kwargs = kwargs

    def run(self):
        def progress_callback(current: int, total: int, message: str):
            self.progress_updated.emit(current, total, message)

        try:
            # Inject progress_callback if target accepts it
            kwargs = dict(self.kwargs)
            kwargs["progress_callback"] = progress_callback
            result = self.target_fn(*self.args, **kwargs)
            self.task_finished.emit(True, result, "")
        except Exception as ex:
            self.task_finished.emit(False, None, str(ex))

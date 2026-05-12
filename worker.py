# Nama  : Muhammad Ravi Rayvansyah
# NIM   : F1D02410078
# Kelas : C

from PySide6.QtCore import QThread, Signal

class ApiWorker(QThread):
    result = Signal(object)
    error = Signal(str)
    finished = Signal()

    def __init__(self, func, *args, **kwargs):
        super().__init__()
        self.func = func
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            res = self.func(*self.args, **self.kwargs)
            self.result.emit(res)
        except Exception as e:
            self.error.emit(str(e))
        finally:
            self.finished.emit()
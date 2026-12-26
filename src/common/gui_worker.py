"""
GUI worker class.
"""

from PySide6.QtCore import QRunnable
from PySide6.QtCore import QObject
from PySide6.QtCore import Signal
from PySide6.QtCore import Slot


class WorkerSignals(QObject):
    log = Signal(str)
    finish = Signal(str, dict)


class GuiWorker(QRunnable):

    def __init__(self, name, worker_function, log_callback, finish_callback, params=()):
        super().__init__()
        self.name = name
        self._worker_function = worker_function
        self._signals = WorkerSignals()
        self._signals.log.connect(log_callback)
        self._signals.finish.connect(finish_callback)
        self._params = params

    @Slot()
    def run(self):
        self._signals.log.emit(f'Run worker: {self.name} . . .')
        result = {
            'success': False,
            'message': ''
        }
        try:
            self._worker_function(self._signals.log.emit, *self._params)
            self._signals.log.emit(f'Worker {self.name} is finished successfully')
            result['success'] = True
            result['message'] = ''
        except Exception as e:
            self._signals.log.emit(f'Error running worker {self.name}\n{e}')
            result['success'] = False
            result['message'] = str(e)
        self._signals.finish.emit(self.name, result)


if __name__ == '__main__':

    import time


    def _worker_function(log, n_tasks, task_delay):
        log(f'Starting {n_tasks} tasks, with {task_delay}s task delay')
        for i in range(n_tasks):
            log(f'Run task {i}')
            time.sleep(task_delay)
        log('tasks finished')


    worker = GuiWorker('Test worker', _worker_function, print, print, (10, 0.5))
    worker.run()

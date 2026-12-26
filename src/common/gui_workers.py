"""
Worker thread for GUI applications.
"""

from PySide6.QtCore import QThread
from PySide6.QtCore import QThreadPool

from src.common.gui_worker import GuiWorker


class GuiWorkers:

    def __init__(self):
        self._worker_pool = QThreadPool.globalInstance()
        self._worker_pool.setMaxThreadCount(QThread.idealThreadCount())
        self._workers = []

    ##########
    # Public #
    ##########

    def get_workers(self):
        return self._workers.copy()

    def clear(self):
        del self._workers[:]

    def add(self, name, worker_function, log_callback, finish_callback, params=()):
        matches = [ w for w in self._workers if w.name == name ]
        if len(matches) > 0:
            raise Exception(f'A worker with name {name} already exists')
        self._workers.append(
            GuiWorker(name, worker_function, log_callback, finish_callback, params)
        )

    def run(self):
        for w in self._workers:
            self._worker_pool.start(w)


if __name__ == "__main__":

    import sys
    import time

    from PySide6.QtCore import Qt
    from PySide6.QtWidgets import QApplication
    from PySide6.QtWidgets import QPushButton
    from PySide6.QtWidgets import QVBoxLayout
    from PySide6.QtWidgets import QWidget

    from src.common.console_widget import ConsoleWidget


    class _TestWindow(QWidget):

        def __init__(self):
            super().__init__()
            self._workers = GuiWorkers()

            self.resize(600, 400)

            self._console = ConsoleWidget()
            self._run_button = QPushButton('Run workers')
            self._run_button.clicked.connect(self._run_workers)

            layout = QVBoxLayout(self)
            layout.addWidget(self._run_button, alignment=Qt.AlignLeft)
            layout.addWidget(self._console)

        @staticmethod
        def _worker_function(log, n_tasks, task_delay):
            log(f'Starting {n_tasks} tasks, with {task_delay}s task delay')
            for i in range(n_tasks):
                log(f'Run task {i}')
                time.sleep(task_delay)
            log('tasks finished')

        def _on_worker_finished(self, name, result):
            self._console.write(f'{name}: {result}')

        def _run_workers(self):
            self._workers.clear()
            self._console.clear()
            for i in range(5):
                self._workers.add(
                    f'Worker {i}',
                    self._worker_function,
                    self._console.write,
                    self._on_worker_finished,
                    (i + 2, 0.5 + i * 0.1)
                )
            self._workers.run()


    app = QApplication(sys.argv)

    window = _TestWindow()
    window.show()

    sys.exit(app.exec())

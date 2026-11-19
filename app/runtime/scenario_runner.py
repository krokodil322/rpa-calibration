from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.constants.spacenames import ExeNames, ActionNames
from app.models import Scenario
from app.utils.logger import Logger

from typing import Callable
from subprocess import Popen
from time import sleep

from pygetwindow import Win32Window


class ScenarioRunner:
	def __init__(self, scenario: Scenario) -> None:
		self.scenario = scenario
		self.exe_starter = ExeStarter()
		self.mouse_ctrl = MouseController()
		self.window_ctrl = WindowController()
		self.logger = Logger()

		self.calls: dict[str, Callable] = {
			ActionNames.MOUSE_MOVE: self.mouse_ctrl.move_to,
			ActionNames.WINDOW_MOVE: self.window_ctrl.move_to,
			ActionNames.LEFT_MOUSE_CLICK: self.mouse_ctrl.left_click,
			ActionNames.RIGHT_MOUSE_CLICK: self.mouse_ctrl.right_click,
			ActionNames.EXE_START: self.exe_starter.start,
			ActionNames.CHANGE_WINDOW_EXE_SIZE: self.window_ctrl.resize_to,
			ActionNames.MOUSE_SCROLL: self.mouse_ctrl.scroll,
			ActionNames.TIMEOUT: sleep
		}

		# ==============================================
		# данные множества нужны для сортировки действий по типам.
		# эта сортировка нужна, ибо каждый тип требует разные аргументы.
		# возможно, в будущем реализация станет более полиморфной.
		# все методы окон
		self._methods_with_kwargs: set[ActionNames, ...] = {
			ActionNames.WINDOW_MOVE,
			ActionNames.CHANGE_WINDOW_EXE_SIZE,
		}

		# все методы мыши
		self._methods_only_args: set[ActionNames, ...] = {
			ActionNames.MOUSE_MOVE,
			ActionNames.LEFT_MOUSE_CLICK,
			ActionNames.RIGHT_MOUSE_CLICK,
			ActionNames.MOUSE_SCROLL,
			ActionNames.TIMEOUT,
		}

		# все методы экзешника(объекта Popen)
		self._exe_methods: set[ActionNames, ...] = {
			ActionNames.EXE_START,
		}
		# ==============================================


		# текущий процесс экзешника
		self.current_popen: Popen | None = None 

		# объект окна текущего экзешника
		self.current_win_obj: Win32Window | None = None

	def run(self) -> None:
		for group_id, group in enumerate(self.scenario, 1):
			for action_id, action in enumerate(group, 1):

				# отлавливаем действие - запуск экзешника
				# ибо объект Popen нам в дальнейшем понадобится
				if action.title in self._exe_methods:
					exe_name: str = action.exe_name
					self.current_popen = self.exe_starter.start(exe_name)
					self.current_win_obj = self.window_ctrl.get_window_with_name(exe_name)
					continue

				# дергаем нужный метод через имя действия
				method: Callable = self.calls.get(action.title)

				# если действие связано с манипуляциями с окном, то
				# обязательно передаем window в аргументе
				# ибо через этот объект и осуществляеются манипуляции с окном.
				if action.title in self._methods_with_kwargs:
					method(*action.args(), window=self.current_win_obj)
					continue

				# действия с мышкой не требуют передачи доп. аргументов
				if action.title in self._methods_only_args:
					method(*action.args())
					continue

				raise TypeError(
					f"{type(action)}, {action.title} отсутствует в множествах типов действий.",
					" Внеси данное действие в одно из множеств: _win_methos, _methods_only_args, _exe_methods",
					" Текущая реализация не позволяет запускать действия без предварительного внесения в тип."
				)



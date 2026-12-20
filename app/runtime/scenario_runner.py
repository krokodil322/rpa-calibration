from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.core.user_handler import UserHandler
from app.core.clipboard_handler import Clipboard
from app.constants.spacenames import ExeNames, ActionNames
from app.constants.config import (
	MAX_RETRIES_ACTION,
	NEXT_EVENT_KEYBIND_IN_INTERACTIVE_MODE
)
from app.constants.exceptions import AssertionError, MaxRetriesLimitExceeded
from app.models import (
	Scenario,
	ExecutionContext, 
	AwaitClickKeyboard,
	Subgroup,
	ActionGroup,
	Action,
	Timeout,
	SequentalRepeaterActionGroup,
	RoundRobinRepeaterActionGroup,
)
from app.utils.logger import Logger
from app.constants.flags import Mode
from app.runtime.executor import Executor

from typing import Any
from subprocess import Popen
from time import sleep

from pygetwindow import Win32Window
import threading


class ScenarioRunner:
	def __init__(self, scenario: Scenario, flags: Mode) -> None:
		self.scenario = scenario
		self._flatten_scenario()
		
		self.flags = flags

		self.ctx = ExecutionContext(
			exe_starter=ExeStarter(),
			mouse_controller=MouseController(),
			window_controller=WindowController(),
			user_handler=UserHandler(),
			clipboard=Clipboard(),
			logger=Logger()
		)

		self.executor = Executor(
			ctx=self.ctx,
			flags=self.flags
		)

		"""
		Отвечают за управление потоками. Ими нужно управлять, ибо
		нужно одновременно выполнять сценарий и отслеживать нажатия
		клавиш от пользователя.
		"""
		self._pause_event = threading.Event()
		self._threading_lock = threading.Lock()

	@staticmethod
	def _print_scenario_titles(action_groups: list[ActionGroup]) -> None:
		for agrp in action_groups:
			print("============================")
			
			print(agrp.id)
			print(f"{agrp.title} | action_group")

			for item in agrp:	
				if isinstance(item, Subgroup):
					print(f"\t{item.title} | subgroup")
					for action in item:
						# print(f"\t{item.id}")
						print(f"\t\t{action.title} | action")
				else:
					# print(f"\t{item.id}")
					print(f"\t{item.title} | action")


			print("============================")

	def _flatten_scenario(self) -> None:
		"""
		Предназначен для линерализации action_groups у объекта Scenario.
		"""
		action_groups: list[ActionGroup] = []

		for obj in self.scenario:
			print(type(obj))
			if isinstance(obj, RoundRobinRepeaterActionGroup):
				action_groups.extend(list(obj) * obj.repeat)
			elif isinstance(obj, SequentalRepeaterActionGroup):
				action_groups.extend(
					ag 
					for ag in obj 
					for _ in range(obj.repeat)
				)
			elif isinstance(obj, ActionGroup):
				action_groups.append(obj)

		self._print_scenario_titles(action_groups)

		self.scenario.action_groups = action_groups

	def run(self) -> None:
		self.executor.run(scenario=self.scenario)

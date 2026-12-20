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

from typing import Any
from subprocess import Popen
from time import sleep

from pygetwindow import Win32Window


class ScenarioRunner:
	# данное действие выполняется для каждого шага, если запущен
	# интерактивный режим через флаг Mode.INTERACTIVE
	AWAITING_ACTION_IN_INTERACTIVE_MODE = \
		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND_IN_INTERACTIVE_MODE)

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

	def _execute(self, action: Action) -> None:
		self.ctx.actions_storage.current_action = action

		# есть 2 условия при котором действие проходит через 
		# интерактивный режим: 1) Флаг интерактивного режима включен.
		# 2) объект действия не является объектом Timeout.
		is_start_interactive_mode = (
			self.flags & Mode.INTERACTIVE == Mode.INTERACTIVE,
			not isinstance(action, Timeout)
		)

		if all(is_start_interactive_mode):
			self.AWAITING_ACTION_IN_INTERACTIVE_MODE.execute(ctx=self.ctx)

		# проект сейчас находится в состоянии когда рестарты бессмысленны
		# поэтому код ниже пока скорее несет характер демонстрации
		retry = 0
		while retry < MAX_RETRIES_ACTION:
			try:
				action.execute(ctx=self.ctx) 
				return None
			except AssertionError as error:
				retry += 1

			self.ctx.logger.warning(f"{action.title} неудачная попытка, запускаем повтор")

		if retry == MAX_RETRIES_ACTION:
			return None
		
		elif retry > MAX_RETRIES_ACTION:
			self.ctx.logger.failure((
				f"Повторная попытка {action.title} не удалась! Лимит повторов исчерпан: "
				f"{retry}/{MAX_RETRIES_ACTION}"
			))
			raise MaxRetriesLimitExceeded()

	def run(self) -> None:
		for group_id, group in enumerate(self.scenario, 1):
			for action_id, item in enumerate(group, 1):
				
				# если подгруппа - итерируемся по ней
				if isinstance(item, Subgroup):
					subgroup = item
					
					for action in subgroup:
						self._execute(action)

				# если сразу action - вызываем
				elif isinstance(item, Action):
					action = item
					self._execute(action)

				else:
					raise TypeError((
						f"item типа {type(item)}. Такой тип объектов не обрабатывается."
					))

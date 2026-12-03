from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.core.user_handler import UserHandler
from app.core.clipboard_handler import Clipboard
from app.constants.spacenames import ExeNames, ActionNames
from app.constants.config import MAX_RETRIES_ACTION
from app.constants.exceptions import AssertionError, MaxRetriesLimitExceeded
from app.models import (
	Scenario,
	ExecutionContext, 
	AwaitClickKeyboard,
	ActionGroup,
	SequentalRepeaterActionGroup,
	RoundRobinRepeaterActionGroup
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
	AWAITING_ACTION_IN_INTERACTIVE_MODE = AwaitClickKeyboard(key="ctrl")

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

	def _flatten_scenario(self) -> None:
		"""
		Предназначен для линерализации action_groups у объекта Scenario.
		"""
		action_groups: list[ActionGroup] = []

		for obj in self.scenario:
			if isinstance(obj, RoundRobinRepeaterActionGroup):
				action_groups.extend(list(obj) * obj.repeat)
			elif isinstance(obj, SequentalRepeaterActionGroup):
				action_groups.extend(ag for ag in obj for _ in range(obj.repeat))
			elif isinstance(obj, ActionGroup):
				action_groups.append(obj)

		for group in action_groups:
			print("============================")
			print(group.id)
			print(group.title)
			print("============================")

		self.scenario.action_groups = action_groups

	def run(self) -> None:
		for group_id, group in enumerate(self.scenario, 1):
			for action_id, action in enumerate(group, 1):
				self.ctx.actions_storage.current_action = action

				if self.flags & Mode.INTERACTIVE == Mode.INTERACTIVE:
					self.AWAITING_ACTION_IN_INTERACTIVE_MODE.execute(ctx=self.ctx)

				# проект сейчас находится в состоянии когда рестарты бессмысленны
				# поэтому код ниже пока скорее несет характер демонстрации
				retry = 0
				while retry < MAX_RETRIES_ACTION:
					try:
						result: Any = action.execute(ctx=self.ctx) 
						break
					except AssertionError as error:

						retry += 1

					self.ctx.logger.warning(f"{action.title} неудачная попытка, запускаем повтор")

				if retry >= MAX_RETRIES_ACTION:
					self.ctx.logger.failure((
						f"Повторная попытка {action.title} не удалась! Лимит повторов исчерпан: "
						f"{retry}/{MAX_RETRIES_ACTION}"
					))
					raise MaxRetriesLimitExceeded()


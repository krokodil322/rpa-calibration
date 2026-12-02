from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.core.user_handler import UserHandler
from app.constants.spacenames import ExeNames, ActionNames
from app.models import Scenario, ExecutionContext, AwaitClickKeyboard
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
		self.flags = flags

		self.ctx = ExecutionContext(
			exe_starter=ExeStarter(),
			mouse_controller=MouseController(),
			window_controller=WindowController(),
			user_handler=UserHandler(),
			logger=Logger()
		)

	def run(self) -> None:
		for group_id, group in enumerate(self.scenario, 1):
			for action_id, action in enumerate(group, 1):
				self.ctx.actions_storage.current_action = action

				if self.flags & Mode.INTERACTIVE == Mode.INTERACTIVE:
					self.AWAITING_ACTION_IN_INTERACTIVE_MODE.execute(ctx=self.ctx)

				result: Any = action.execute(ctx=self.ctx) 



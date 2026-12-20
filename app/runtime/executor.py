from app.models import (
	Scenario,
	Action,
	AwaitClickKeyboard,
	ExecutionContext,
	Subgroup,
	Timeout,
)
from app.constants.config import (
	MAX_RETRIES_ACTION,
	NEXT_EVENT_KEYBIND_IN_INTERACTIVE_MODE
)
from app.constants.flags import Mode
from app.constants.exceptions import MaxRetriesLimitExceeded


class Executor:
	# данное действие выполняется для каждого шага, если запущен
	# интерактивный режим через флаг Mode.INTERACTIVE
	AWAITING_ACTION_IN_INTERACTIVE_MODE = \
		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND_IN_INTERACTIVE_MODE)

	def __init__(self, ctx: ExecutionContext, flags: Mode) -> None:
		self.ctx = ctx
		self.flags = flags

		self.current_action: Action | None = None
		self.running: bool = True

	def execute(self, action: Action) -> None:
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

	def run(self, scenario: Scenario) -> None:
		for action in scenario.tree_iter():
			self.current_action = action
			self.execute(action)		






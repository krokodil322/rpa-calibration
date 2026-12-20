from __future__ import annotations

from app.constants.spacenames import ActionNames
from app.constants.exceptions import AssertionError
from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.core.user_handler import UserHandler
from app.core.clipboard_handler import Clipboard
from app.utils.logger import Logger

from subprocess import Popen
from dataclasses import dataclass, field
from collections.abc import Generator
from typing import Any
from abc import abstractmethod
import uuid

from pygetwindow import Win32Window


@dataclass(kw_only=True)
class Action:
	"""
	Базовый класс описывающий любое действие.
	Используется для аннотации и сокращения объема кода.
	"""
	# идентификатор действия, нужен для истории
	id: uuid.UUID = field(init=False)

	# ссылка на дедушку(action_group)
	grand_parent: "ActionGroup | None" = field(default=None)
	# ссылка на родителя(subgroup)
	parent: "Subgroup | None" = field(default=None)

	# ссылка на предыдущий объект
	prev: Action | None = field(default=None)
	# ссылка на следующий объект
	next: Action | None = field(default=None)

	def __post_init__(self) -> None:
		"""Генерирует uuid для каждого объекта действия"""
		self.id = uuid.uuid4()

	@abstractmethod
	def execute(self, ctx: ExecutionContext) -> tuple[Any, ...]:
		"""
		Данный метод обязательно реализовать
		в любой модели Действия.

		Он отвечает за выполнение дейсвтия модели
		через переданный контекст
		"""
		pass


@dataclass(slots=True)
class AwaitClickKeyboard(Action):
	key: str
	title: str = ActionNames.AWAIT_CLICK_KEY_KEYBOARD

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.user_handler.await_click_key_keyboard(
			current_action=ctx.actions_storage.current_action,
			key=self.key
		)

	def values(self) -> tuple[str]:
		return self.key, 


@dataclass(slots=True)
class ActionStorage:
	current_win_32_obj: Win32Window | None = field(default=None)
	current_popen: Popen | None = field(default=None)
	current_action: Action | None = field(default=None)


@dataclass(slots=True)
class ExecutionContext:
	"""
	Модель контекста. Вещь крайне удобная, по сути,
	дополняет полиморфизм программе.
	"""
	exe_starter: ExeStarter
	mouse_controller: MouseController
	window_controller: WindowController
	user_handler: UserHandler
	clipboard: Clipboard
	logger: Logger

	# объект для обмена данными между шагами
	actions_storage: ActionStorage = field(default_factory=ActionStorage)


@dataclass(slots=True)
class Timeout(Action):
	value: int | float
	title: str = ActionNames.TIMEOUT

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.user_handler.timeout(tmout=self.value)

	def values(self) -> tuple[int | float]:
		return self.value, 


@dataclass(slots=True)
class LeftMouseClickAction(Action):
	"""
	Левый клик мыши
	x, y - координаты где нужно сделать левый клик мыши.
	"""
	x: int | None = field(default=None)
	y: int | None = field(default=None)
	title: str = ActionNames.LEFT_MOUSE_CLICK

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.left_click(x=self.x, y=self.y)

	def values(self) -> tuple[int | None, ...]:
		return self.x, self.y


@dataclass(slots=True)
class RightMouseClickAction(Action):
	"""
	Правый клик мыши
	x, y - координаты где нужно сделать правый клик мыши.
	"""
	x: int | None = field(default=None)
	y: int | None = field(default=None)
	title: str = ActionNames.RIGHT_MOUSE_CLICK

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.right_click(x=self.x, y=self.y)

	def values(self) -> tuple[int | None, ...]:
		return self.x, self.y


@dataclass(slots=True)
class MouseMoveAction(Action):
	"""
	Перемещение курсора мыши
	x, y - координаты куда переместится курсор мыши.
	"""
	x: int
	y: int
	title: str = ActionNames.MOUSE_MOVE

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.move_to(x=self.x, y=self.y)

	def values(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(slots=True)
class MouseScrollAction(Action):
	"""
	Движение колесиком мыши
	value - числовое значение на которое следует прокрутить колесиком мыши.
	"""
	value: int
	title: str = ActionNames.MOUSE_SCROLL

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.scroll(value=self.value)

	def values(self) -> tuple[int]:
		return self.value, 


@dataclass(slots=True)
class WindowMoveAction(Action):
	"""
	Переместить окно программы
	x, y - координаты пикселей куда нужно переместить окно.
	x, y - в это место переместится левый верхний угол окна программы.
	"""
	x: int
	y: int
	title: str = ActionNames.WINDOW_MOVE

	def execute(self, ctx: ExecutionContext) -> None:
		win_32_obj: Win32Window = ctx.actions_storage.current_win_32_obj

		ctx.window_controller.move_to(
			x=self.x, 
			y=self.y,
			window=win_32_obj
		)

	def values(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(slots=True)
class ChangeWindowSizeAction(Action):
	row_size: int
	col_size: int
	title: str = ActionNames.CHANGE_WINDOW_EXE_SIZE

	def execute(self, ctx: ExecutionContext) -> None:
		win_32_obj: Win32Window = ctx.actions_storage.current_win_32_obj

		ctx.window_controller.resize_to(
			row_size=self.row_size,
			col_size=self.col_size,
			window=win_32_obj
		)

	def values(self) -> tuple[int, int]:
		return self.row_size, self.col_size


@dataclass(slots=True)
class WriteDataAction(Action):
	data: str
	interval: float = field(default=0.05)
	title: str = ActionNames.WRITE_DATA

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.write(
			data=self.data,
			interval=self.interval
		)

	def values(self) -> tuple[str, float]:
		return self.data, self.interval

@dataclass(slots=True)
class PressKeyAction(Action):
	key: str
	title: str = ActionNames.PRESS_KEYS

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.press(key=self.key)

	def values(self) -> tuple[str]:
		return self.key, 


@dataclass(slots=True)
class PressHotkeyAction(Action):
	keys: tuple[str, ...]
	title: str = ActionNames.PRESS_HOTKEY

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.mouse_controller.hotkey(*self.keys)

	def values(self) -> tuple[str, ...]:
		return self.keys

@dataclass(slots=True)
class ExeStartAction(Action):
	"""
	Запустить экзешник
	В качестве передаваемых значений exe_name
	следует использовать имена программ прописанные в классе
	ExeNames в файле app/constants/spacenames.py
	"""
	exe_name: str
	title: str = ActionNames.EXE_START

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.actions_storage.current_popen = \
			ctx.exe_starter.start(exe_name=self.exe_name)
		
		ctx.actions_storage.current_win_32_obj = \
			ctx.window_controller.get_window_with_name(
				name=self.exe_name
			)

	def values(self) -> tuple[str]:
		return self.exe_name, 


@dataclass(slots=True)
class ExeStopAction(Action):
	exe_name: str
	title: str = ActionNames.EXE_STOP

	def execute(self, ctx: ExecutionContext) -> None:
		ctx.exe_starter.stop(exe_name=self.exe_name)

	def values(self) -> tuple[str]:
		return self.exe_name, 


@dataclass(slots=True)
class AssertClipboardDataAction(Action):
	"""
	Сверяет данные из буфера обмена с assertion_value.

	У этой модели есть assertion_value.
	По этому полю производится сопоставление
	данных из буфера обмена с ожидаемым результатом.

	Если данные совпали запускается следующее действие.
	Если не совпали, то обрабатываем данную ситуацию.
	"""
	assertion_value: str
	title: str = ActionNames.COPY_AND_ASSERT_VALUE

	def execute(self, ctx: ExecutionContext) -> None:
		value: str | None = ctx.clipboard.get_data()

		if value != self.assertion_value:
			raise AssertionError((
				"Ожидаемый результат не совпал с полученными данными\n"
				f"assertion_value: {self.assertion_value}\n"
				f"getted_value: {value}"
			))

	def values(self) -> tuple[str]:
		return self.assertion_value, 


@dataclass(slots=True)
class Subgroup:
	"""
	Объекты данного класса ниже по уровню, чем ActionGroup.
	То есть они могут быть элементами ActionGroup, но
	выше, чем отдельный объект Action, ибо Subgroup
	содержит в себе объекты Action.
	"""
	id: uuid.UUID = field(init=False)
	title: str
	actions: tuple[Action, ...]

	def __post_init__(self) -> None:
		self.id = uuid.uuid4()

	def __iter__(self) -> Generator[Action, None, None]:
		yield from self.actions


@dataclass(slots=True)
class ActionGroup:
	"""
	Отвечает за хранение действий.
	По сути, один объект данного класса - это набор действий.
	"""
	id: str
	title: str
	actions: tuple[Action | Subgroup, ...]

	def __iter__(self) -> Generator[Action, None, None]:
		yield from self.actions


@dataclass(slots=True)
class RepeaterActionGroup:
	"""
	Данная модель предназначена для удобства написания сценария.
	Она позволяет многократно повторять исполнение одной и той же
	группы(либо групп) действий, где кол-во повторений равно repeat.

	Группу можно вставить не одну, а несколько и тогда они
	будут исполняться спецефическим образом. Режим прохода
	по группам действий зависит от режима.

	Режим определятся через указанный в сценарии класс.
	Всего есть 2 режима:
	1) SequentalRepeaterActionGroup
	2) RoundRobinRepeaterActionGroup

	На практике: У тебя 12 плат, ты же не будешь через CTRL+C
	прописывать одни и те же группы действий 12 раз? 
	Это лишнее...

	ScenarioRunner сам понимает, что с данным объеком делать.
	Он просто берет указанную ссылку на action_group и дублирует
	эту ссылку в action_groups сценария столько раз сколько указано
	в repeat в нужное место.
	"""
	id: uuid.UUID = field(init=False)
	action_groups: tuple[ActionGroup, ...]
	repeat: int

	def __post_init__(self) -> None:
		self.id = uuid.uuid4()

	def __iter__(self) -> Generator[ActionGroup, None, None]:
		yield from self.action_groups


@dataclass(slots=True)
class SequentalRepeaterActionGroup(RepeaterActionGroup):
	"""
	Выгрузить всё из первого ящика, потом из второго,
	потом из 3-го и так до конца, пока из всех ящиков
	не будет извлечено.
	"""
	pass


@dataclass(slots=True)
class RoundRobinRepeaterActionGroup(RepeaterActionGroup):
	"""Брать по одному элементу из каждого ящика по кругу"""
	pass


@dataclass(slots=True)
class Scenario:
	"""
	Отвечает за хранение групп действий.
	Объект данного класса, скорее всего, будет всего один.
	Ибо он и будет составлять весь порядок исполнения программы.
	"""
	id: str
	title: str
	action_groups: tuple[ActionGroup | RepeaterActionGroup, ...]

	def __init__(self) -> None:
		self._tile_scenario()
		self._build_links()

	def __iter__(self) -> Generator[ActionGroup, None, None]:
		yield from self.action_groups

	def tree_iter(self) -> Action:
		for agrp in self:
			for item in agrp:
				if isinstance(item, Subgroup):
					yield from item
				elif isinstance(item, Action):
					yield item				

	def _tile_scenario(self) -> None:
		"""
		Мутабельный метод который дублирует
		action_groups, если в аргумент action_group
		были переданы наследники RepeaterActionGroup.
	
		Примерная логика работы:	
			RoundRobinRepeaterActionGroup:
				(1, 2, 3) -> (1, 2, 3, 1, 2, 3, 1, 2, 3)
			SequentalRepeaterActionGroup:
				(1, 2, 3) -> (1, 1, 1, 2, 2, 2, 3, 3, 3)

		Результат запихивает в свой же атрибут action_group
		перетирая при этом старое значение.
		"""
		action_groups: list[ActionGroup] = []

		for obj in self.scenario:
			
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

		self.action_groups = action_groups

	def _appoint_links(
		grand_parent: ActionGroup,
		parent: Subgroup | None,
		prev_action: Action | None,
		action: Action
	) -> None:
		if prev_action is not None:
			prev_action.next = action

		action.grand_parent = agrp
		action.parent = parent
		action.prev = prev_action

	def _build_links(self) -> None:
		prev_action: Action | None = None

		for agrp in self:
			for item in agrp:
				if isinstance(item, Subgroup):
					for action in item:
						self._appoint_links(
							grand_parent=agrp,
							parent=item,
							prev_action=prev_action,
							action=action
						)
						prev_action = action 

				elif isinstance(item, Action):
					self._appoint_links(
						grand_parent=agrp,
						parent=None,
						prev_action=prev_action,
						action=action
					)
					prev_action = action




@dataclass(slots=True)
class ExecutionPosition:
	"""
	Данный класс отвечает за сохранение текущего исполняемого
	действия сценария, группы действия, действия.
	Он нужен для создания истории выполненных действий.
	Сама история нужна для возможности откатов всей системы.
	"""
	group_id: int
	action_id: int


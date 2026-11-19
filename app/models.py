from app.constants.spacenames import ActionNames

from dataclasses import dataclass
from collections.abc import Generator
from abc import ABC



class Action(ABC):
	"""
	Базовый, абстрактный класс описывающий любое действие.
	Пока что используется чисто для удобства аннотации типов.
	"""
	pass


@dataclass(frozen=True)
class Timeout(Action):
	value: int | float
	title: str = ActionNames.TIMEOUT

	def args(self) -> tuple[int | float]:
		return self.value, 


@dataclass(frozen=True)
class LeftMouseClickAction(Action):
	"""
	Левый клик мыши
	x, y - координаты где нужно сделать левый клик мыши.
	"""
	x: int | None = None
	y: int | None = None
	title: str = ActionNames.LEFT_MOUSE_CLICK

	def args(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(frozen=True)
class RightMouseClickAction:
	"""
	Правый клик мыши
	x, y - координаты где нужно сделать правый клик мыши.
	"""
	x: int | None = None
	y: int | None = None
	title: str = ActionNames.RIGHT_MOUSE_CLICK

	def args(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(frozen=True)
class MouseMoveAction:
	"""
	Перемещение курсора мыши
	x, y - координаты куда переместится курсор мыши.
	"""
	x: int
	y: int
	title: str = ActionNames.MOUSE_MOVE

	def args(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(frozen=True)
class MouseScrollAction:
	"""
	Движение колесиком мыши
	value - числовое значение на которое следует прокрутить колесиком мыши.
	"""
	value: int
	title: str = ActionNames.MOUSE_SCROLL

	def args(self) -> tuple[int]:
		return self.value, 


@dataclass(frozen=True)
class WindowMoveAction:
	"""
	Переместить окно программы
	x, y - координаты пикселей куда нужно переместить окно.
	x, y - в это место переместится левый верхний угол окна программы.
	"""
	x: int
	y: int
	title: str = ActionNames.WINDOW_MOVE

	def args(self) -> tuple[int, int]:
		return self.x, self.y


@dataclass(frozen=True)
class ChangeWindowSizeAction:
	row_size: int
	col_size: int
	title: str = ActionNames.CHANGE_WINDOW_EXE_SIZE

	def args(self) -> tuple[int, int]:
		return self.row_size, self.col_size	


@dataclass(frozen=True)
class ExeStartAction:
	"""
	Запустить экзешник
	В качестве передаваемых значений exe_name
	следует использовать имена программ прописанные в классе
	ExeNames в файле app/constants/spacenames.py
	"""
	exe_name: str
	title: str = ActionNames.EXE_START

	def args(self) -> tuple[str]:
		return self.exe_name,


@dataclass(frozen=True)
class ActionGroup:
	"""
	Отвечает за хранение действий.
	По сути, один объект данного класса - это набор действий.
	"""
	id: str
	title: str
	actions: tuple[Action, ...]

	def __iter__(self) -> Generator[Action, None, None]:
		yield from self.actions


@dataclass(frozen=True)
class Scenario:
	"""
	Отвечает за хранение групп действий.
	Объект данного класса, скорее всего, будет всего один.
	Ибо он и будет составлять весь порядок исполнения программы.
	"""
	id: str
	title: str
	action_groups: tuple[ActionGroup, ...]

	def __iter__(self) -> Generator[ActionGroup, None, None]:
		yield from self.action_groups


@dataclass(frozen=True)
class ExecutionPosition:
	"""
	Данный класс отвечает за сохранение текущего исполняемого
	действия сценария, группы действия, действия.
	Он нужен для создания истории выполненных действий.
	Сама история нужна для возможности откатов всей системы.
	"""
	group_id: int
	action_id: int


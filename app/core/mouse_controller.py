import pyautogui as pg



class MouseController:
	"""
	Отвечает за движения мыши, клики, координаты курсора.
	В общем, за любые дейсвтия мышкой.

	Использует для этого модуль pyautogui.
	По сути - просто дополнительный слой абстракии для 
	модуля pyautogui, для удобства.
	"""
	@staticmethod
	def get_position() -> tuple[int, int]:
		"""
		Возвращает текущие координаты курсорса.
		"""
		return tuple(pg.position())

	@staticmethod
	def move_to(x: int, y: int) -> None:
		"""
		Переносит курсор по координатам x, y.
		"""
		pg.moveTo(x, y)

	@staticmethod
	def left_click(x: int, y: int) -> None:
		"""
		Делает клик левой кнопкой мыши.
		"""
		pg.click(x, y)

	@staticmethod
	def double_left_click() -> None:
		"""
		Делает двойной клик левой кнопкой мыши.
		"""
		pg.doubleClick()

	@staticmethod
	def right_click() -> None:
		"""
		Делает клик правой кнопкой мыши.
		"""
		pg.rightClick()

	@staticmethod
	def scroll(value: int) -> None:
		"""Делает скролл колесиком мыши."""
		pg.scroll(value)

	@staticmethod
	def write(data: str, interval: float) -> None:
		"""Вводит текст"""
		pg.write(data, interval=interval)

	@staticmethod
	def press(key: str) -> None:
		"""Эмулирует нажатие кнопки"""
		pg.press(key)

	@staticmethod
	def hotkey(*keys) -> None:
		"""Эмуляция нажатия хоткея"""
		pg.hotkey(*keys)
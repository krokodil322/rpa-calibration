import pygetwindow as gw
from pygetwindow import Win32Window


class WindowController:
	"""
	Отвечает за работу с окнами.
	"""
	def _verify_window_name(self, name: str) -> None:
		if self._check_title_in_all_names(name) is False:
			raise ValueError(
				f"name={name} not in spacenames windows title names.",
				f"all names: {self.get_all_windows_titles()}"
			)

	def _check_title_in_all_names(self, name: str) -> bool:
		"""
		Определяет есть имя name в списке имен всех запущенных программ.
		True - если есть, иначе - False.
		"""
		return name in self.get_all_windows_titles()

	@staticmethod
	def get_all_windows_titles() -> list[str]:
		"""
		Возвращает список всех имен запущенных программ.
		"""
		return gw.getAllTitles()

	def get_window_with_name(self, name: str) -> Win32Window:
		"""
		Возвращает объект Win32Windows запущенного экзешника.
		Через этот объект можно манипулировать окном экзешника.
		Если name не был найден в пространстве имен запущенных окон,
		то выдает ошибку - ValueError.
		"""
		self._verify_window_name(name)
		window: Win32Window | None = gw.getWindowsWithTitle(name)
		
		if window is None:
			raise ValueError(
				"method getWindowsWithTitle returned None..."
			)

		return window[0]

	@staticmethod
	def activate(window: Win32Window) -> None:
		"""Выводит окно экзешника на передний план."""
		window.activate()

	@staticmethod
	def minimize(window: Win32Window) -> None:
		"""Сворачивает окно экзешника."""
		window.minimize()

	@staticmethod
	def restore(window: Win32Window) -> None:
		"""Развернуть окно экзешника из свернутого состояния."""
		window.restore()

	@staticmethod
	def move_to(x: int, y: int, window: Win32Window) -> None:
		"""Переместить окно по координатам x, y"""
		window.moveTo(x, y)

	@staticmethod
	def resize_to(row_size: int, col_size: int, window: Win32Window) -> None:
		"""Изменить размер окна на размер row_size, col_size"""
		window.resizeTo(row_size, col_size)

	@staticmethod
	def close(window: Win32Window) -> None:
		"""
		Закрыть окно. Спорный метод, вряд ли буду использовать.
		Могут возникнуть конфликты с классом WindowController, ибо
		он внутри себя, в атрибуте self.popens хранит объекты процессов
		экзешников. Хотя, у этого класса есть метод is_alive()...
		"""
		window.close()

	@staticmethod
	def get_coords_window(window: Win32Window) -> tuple[int, int]:
		"""Возвращает координаты x, y верхнего левого угла окна экзешника"""
		return window.left, window.top


if __name__ == "__main__":
	win_ctrl = WindowController()
	print(win_ctrl.get_all_windows_titles())

	for title in win_ctrl.get_all_windows_titles():
		print(title, list(title))

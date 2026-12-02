from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Action

import ctypes
import keyboard as kb

from time import sleep


user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32


class UserHandler:
	AWAIT_STARTING = "ok"		

	def await_user(self) -> None:
		while True:
			user_data: str = input("\nВведи 'ok' когда будешь готов: ")
			user_data = user_data.lower().strip()

			if user_data == self.AWAIT_STARTING:
				break

	def timeout(self, tmout: int | float) -> None:
		sleep(tmout)

	@staticmethod
	def _set_console_topmost() -> None:
		"""Держит консоль поверх других окон"""
		hwnd = kernel32.GetConsoleWindow()

		if not hwnd:
			return None

		owner = user32.GetWindow(hwnd, 4)  # Для Windows Terminal
		target_hwnd = owner if owner else hwnd

		# HWND_TOPMOST = -1 (поверх всех), HWND_NOTOPMOST = -2 (обычный режим)
		flag = -1
		
		# SWP_NOMOVE | SWP_NOSIZE = 0x0001 | 0x0002 = 0x0003
		user32.SetWindowPos(target_hwnd, flag, 0, 0, 0, 0, 0x0003)

	def await_click_key_keyboard(
		self, 
		current_action: Action, 
		key: str
	) -> None:
		print((
			f"Текущее действие: {current_action.title} values: {current_action.values()}\n"
			f"Нажми клавишу '{key}' чтобы начать следующее действие."
		))
		self._set_console_topmost()
		kb.wait(key)

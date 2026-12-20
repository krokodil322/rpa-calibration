from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from app.models import Action

from app.constants.config import (
	STOP_SCENARIO_HOTKEY,
	CONTINUE_SCENARIO_HOTKEY,
	UNDO_HOTKEY,
	REDO_HOTKEY
)

import ctypes
import keyboard as kb

from time import sleep


user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32


class UserHandler:
	AWAIT_STARTING = "ok"		

	# def __init__(self) -> None:
	# 	self._init_hotkeys()

	# @staticmethod
	# def _init_hotkeys() -> None:
	# 	kb.add_hotkey()
	# 	kb.add_hotkey()
	# 	kb.add_hotkey()
	# 	kb.add_hotkey()

	@staticmethod
	def _set_console_topmost() -> None:
		"""Держит консоль поверх других окон"""
		hwnd = kernel32.GetConsoleWindow

		if not hwnd:
			return None

		owner = user32.GetWindow(hwnd, 4)
		target_hwnd = owner if owner else hwnd

		flag = -1
		
		user32.SetWindowPos(target_hwnd, flag, 0, 0, 0, 0, 0x0003)

	def await_user(self) -> None:
		while True:
			user_data: str = input("\nВведи 'ok' когда будешь готов: ")
			user_data = user_data.lower().strip()

			if user_data == self.AWAIT_STARTING:
				break
	
	def timeout(self, tmout: int | float) -> None:
		sleep(tmout)
	
	def await_click_key_keyboard(
		self, 
		current_action: Action, 
		key: str
	) -> None:
		print((
			f"Действие: {current_action.title} values: {current_action.values()}\n"
			f"Нажми клавишу '{key}' чтобы начать это действие."
		))
		self._set_console_topmost()
		kb.wait(key)






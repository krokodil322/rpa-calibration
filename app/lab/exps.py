from app.core.exe_starter import ExeStarter
from app.core.mouse_controller import MouseController
from app.core.window_controller import WindowController
from app.constants.spacenames import ExeNames

from pygetwindow import Win32Window
import pygetwindow
from time import sleep


def open_win_and_move_to(
	x: int, 
	y: int,
	exe_name: ExeNames,
	delay: int | float=1
) -> None:
	starter = ExeStarter()
	starter.start(exe_name)
	sleep(delay)

	win_ctrl = WindowController()
	sleep(delay)

	win: Win32Window = win_ctrl.get_window_with_name(exe_name)
	sleep(delay)

	win_ctrl.move_to(win, x, y)


def get_cursor_coords() -> tuple[int, int]:
	return MouseController().get_position()


def print_all_windows_exe_titles() -> None:
	# нужен для отладки
	sleep(3)
	win_ctrl = WindowController()

	for window in pygetwindow.getAllWindows():
		print(
			f"Title: {window.title!r}",
			f"HWND: {window._hWnd}",
			f"Position: {window.left}, {window.top}"
		)

if __name__ == "__main__":
	# open_win_and_move_to(
	# 	x=0,
	# 	y=0,
	# 	exe_name=ExeNames.PICKIT3_WINDOW_NAME,	
	# )

	# print(*get_cursor_coords())

	print_all_windows_exe_titles()




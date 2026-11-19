from enum import StrEnum



class ExeNames(StrEnum):
	"""
	Имена запущенных экзешников.
	Через эти имена библиотека pygetwindow будет
	взаимодействовать с окнами уже запущенных программ.
	"""
	MODE_BUS_WINDOW_NAME = "mb"
	PICKIT3_WINDOW_NAME = "PICkit 3 Programmer - BUR162473687"
	NDSTUNER_WINDOW_NAME = "NDSTuner"


class ActionNames(StrEnum):
	"""Имена конкретных действий(самых маленьких единиц действий в проге)"""
	MOUSE_MOVE = "mouse-move"
	WINDOW_MOVE = "window-move"
	LEFT_MOUSE_CLICK = "left-mouse-click"
	RIGHT_MOUSE_CLICK = "right-mouse-click"
	EXE_START = "exe-start"
	CHANGE_WINDOW_EXE_SIZE = "change-window-exe-size"
	MOUSE_SCROLL = "mouse-scroll"
	TIMEOUT = "timeout"


class ActionGroupNames(StrEnum):
	"""Имена групп дейсвтий"""
	MODE_BUS_START = "mode-bus-start"


# название сценария(нет смысла плодить класс пока что)
RPA_CALIBRATION = "rpa-calibration"


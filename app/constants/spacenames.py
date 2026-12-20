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
	EXE_STOP = "exe-stop"
	CHANGE_WINDOW_EXE_SIZE = "change-window-exe-size"
	MOUSE_SCROLL = "mouse-scroll"
	TIMEOUT = "timeout"
	WRITE_DATA = "write-data"
	PRESS_KEYS = "press-keys"
	PRESS_HOTKEY = "press-hotkey"
	AWAIT_USER = "await-user"
	AWAIT_CLICK_KEY_KEYBOARD = "await-click-key-keyboard"
	COPY_AND_ASSERT_VALUE = "copy-and-assert-value"


class SubgroupNames(StrEnum):
	OPEN_TAB_TEMPERATURE = "open-tab-temperature"
	HIGHLIGHT_ALL_REGISTER = "highlight-all-register"
	PRESS_BTN_SURVEY = "press-btn-survey"
	PRESS_BTN_WRITE = "press-btn-write"
	PRESS_BTN_READ = "press-btn-read"
	CHECK_CONNECT_WITH_PLATE = "check-connect-with-plate"
	CLICK_FIELD_REGISTER_ADDRESS = "click-field-register-address"
	CLICK_FIELD_VALUE = "click-field-value"
	CLEAR_FIELD = "clear-field"
	COPY_FIELD_INTO_CLIPBOARD = "copy-field-into-clipboard"
	REMOVE_HIGHTLIGHT_ALL_REGISTER = "remove-highlight-all-register"
	OFF_WARNING_MODAL = "off-warning-modal"

class ActionGroupNames(StrEnum):
	"""Имена групп дейсвтий"""
	MODE_BUS_START = "mode-bus-start"
	MODE_BUS_STOP = "mode-bus-stop"
	SET_PROGRAMMING_MODE = "set-programming-mode"
	SET_ZERO_TEMPERATURE = "set-zero-temperature"



class ScenarioNames(StrEnum):
	"""Имена сценариев"""
	CALIBRATION_PLATE = "calibration-plate"



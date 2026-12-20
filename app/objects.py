from app.models import (
	Timeout,
	LeftMouseClickAction,
	RightMouseClickAction,
	MouseMoveAction,
	MouseScrollAction,
	WindowMoveAction,
	ChangeWindowSizeAction,
	PressHotkeyAction,
	ExeStartAction,
	AwaitClickKeyboard,
	PressKeyAction,
	ExeStopAction,
	WriteDataAction,
	Subgroup,
	AssertClipboardDataAction,
	ActionGroup,
	SequentalRepeaterActionGroup,
	RoundRobinRepeaterActionGroup,
	Scenario,
)
from app.constants.spacenames import (
	ActionGroupNames,
	ExeNames,
	ScenarioNames,
	SubgroupNames
)
from app.constants.config import (
	TIMEOUT_AFTER_STARTING_POPEN,
	TIMEOUT_AFTER_MOVE_MOUSE,
	TIMEOUT_AFTER_INJECT_REGISTER,
	NEXT_EVENT_KEYBIND
)

import uuid


# Подгруппы
# -------------------------------------------------------------------
# открыть вкладку "Температура"
OPEN_TAB_TEMPERATURE = Subgroup(
	title=SubgroupNames.OPEN_TAB_TEMPERATURE,
	actions=(
		MouseMoveAction(x=333, y=102),
		LeftMouseClickAction(),
	)
)

# выделить все регистры
HIGHLIGHT_ALL_REGISTER = Subgroup(
	title=SubgroupNames.HIGHLIGHT_ALL_REGISTER,
	actions=(
		MouseMoveAction(x=62, y=128),
		LeftMouseClickAction(),
	)
)

# убрать все выделенные регистры
REMOVE_HIGHTLIGHT_ALL_REGISTER = Subgroup(
	title=SubgroupNames.REMOVE_HIGHTLIGHT_ALL_REGISTER ,
	actions=(
		MouseMoveAction(x=62, y=128),
		LeftMouseClickAction(),
	)
)

OFF_WARNING_MODAL = Subgroup(
	title=SubgroupNames.OFF_WARNING_MODAL,
	actions=(
		MouseMoveAction(x=547, y=527),
		LeftMouseClickAction(),
	)
)

# нажать кнопку "Опрос"
PRESS_BTN_SURVEY = Subgroup(
	title=SubgroupNames.PRESS_BTN_SURVEY,
	actions=(
		MouseMoveAction(x=921, y=216),
		LeftMouseClickAction(),
	)
)

# нажать кнопку "Запись"
PRESS_BTN_WRITE = Subgroup(
	title=SubgroupNames.PRESS_BTN_WRITE,
	actions=(
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),
	)
)

PRESS_BTN_READ = Subgroup(
	title=SubgroupNames.PRESS_BTN_READ,
	actions=(
		MouseMoveAction(x=916, y=377),
		LeftMouseClickAction(),
	)
)

# проверить соединение платы с компом через показания поля
CHECK_CONNECT_WITH_PLATE = Subgroup(
	title=SubgroupNames.CHECK_CONNECT_WITH_PLATE,
	actions=(
		MouseMoveAction(x=420, y=203),
		LeftMouseClickAction(),
		PressHotkeyAction(keys=("ctrl", "c")),
		AssertClipboardDataAction(assertion_value="0.0"),
	)
)

# навестись на поле "Адрес регистра" и кликнуть его
CLICK_FIELD_REGISTER_ADDRESS = Subgroup(
	title=SubgroupNames.CLICK_FIELD_REGISTER_ADDRESS,
	actions=(
		MouseMoveAction(x=874, y=267),
		LeftMouseClickAction(),
	)
)

# навестись на поле "Значение" и кликнуть его
CLICK_FIELD_VALUE = Subgroup(
	title=SubgroupNames.CLICK_FIELD_VALUE,
	actions=(
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
	)
)

# отчистить выделенное поле(то место, куда кликнула ЛКМ)
CLEAR_FIELD = Subgroup(
	title=SubgroupNames.CLEAR_FIELD,
	actions=(
		PressHotkeyAction(keys=("ctrl", "a")),
		PressKeyAction(key="backspace"),
	)
)

COPY_FIELD_INTO_CLIPBOARD = Subgroup(
	title=SubgroupNames.COPY_FIELD_INTO_CLIPBOARD,
	actions=(
		PressHotkeyAction(keys=("ctrl", "a")),
		PressHotkeyAction(keys=("ctrl", "c")),
	)
)
# -------------------------------------------------------------------

# Группы действий
# -------------------------------------------------------------------
MODE_BUS_START = ActionGroup(
	id=uuid.uuid4(),
	title=ActionGroupNames.MODE_BUS_START,
	actions=(
		ExeStartAction(exe_name=ExeNames.MODE_BUS_WINDOW_NAME),
		ChangeWindowSizeAction(row_size=1000, col_size=1000),
		WindowMoveAction(x=0, y=0),
		MouseMoveAction(x=754, y=75),
		LeftMouseClickAction(),
		Timeout(TIMEOUT_AFTER_MOVE_MOUSE),
		MouseMoveAction(x=754, y=100),
		MouseScrollAction(value=-500),
		MouseMoveAction(x=827, y=141),
		LeftMouseClickAction(),
	)
)

MODE_BUS_STOP = ActionGroup(
	id=uuid.uuid4(),
	title=ActionGroupNames.MODE_BUS_STOP,
	actions=(
		ExeStopAction(exe_name=ExeNames.MODE_BUS_WINDOW_NAME),
	)
)

SET_PROGRAMMING_MODE = ActionGroup(
	id=uuid.uuid4(),
	title=ActionGroupNames.SET_PROGRAMMING_MODE,
	actions=(
		# БАЗОВАЯ НАСТРОЙКА И ПОДКЛЮЧЕНИЕ
		# ------------------------------------------------------------
		OPEN_TAB_TEMPERATURE,
		HIGHLIGHT_ALL_REGISTER,
		PRESS_BTN_SURVEY,
		CHECK_CONNECT_WITH_PLATE,
		# ------------------------------------------------------------

		# ВВОД РЕГИСТРОВ 255, 319, 310
		# ------------------------------------------------------------
		CLICK_FIELD_REGISTER_ADDRESS,
		CLEAR_FIELD,
		WriteDataAction(data="255"),

		CLICK_FIELD_VALUE,
		WriteDataAction(data="200"),

		PRESS_BTN_WRITE,

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		PRESS_BTN_READ,

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		CLICK_FIELD_VALUE,
		COPY_FIELD_INTO_CLIPBOARD,
		AssertClipboardDataAction(assertion_value="200.0"),

		CLICK_FIELD_REGISTER_ADDRESS,
		CLEAR_FIELD,
		WriteDataAction(data="319"),

		CLICK_FIELD_VALUE,
		CLEAR_FIELD,
		WriteDataAction(data="0"),

		PRESS_BTN_WRITE,

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		PRESS_BTN_READ,

		CLICK_FIELD_VALUE,
		COPY_FIELD_INTO_CLIPBOARD,
		AssertClipboardDataAction(assertion_value="0.0"),

		CLICK_FIELD_REGISTER_ADDRESS,
		CLEAR_FIELD,
		CLICK_FIELD_VALUE,
		WriteDataAction(data="310"),

		CLICK_FIELD_VALUE,
		CLEAR_FIELD,
		WriteDataAction(data="40"),

		PRESS_BTN_WRITE,

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		PRESS_BTN_READ,

		CLICK_FIELD_VALUE,
		COPY_FIELD_INTO_CLIPBOARD,
		AssertClipboardDataAction(assertion_value="40.0"),

		REMOVE_HIGHTLIGHT_ALL_REGISTER,

		OFF_WARNING_MODAL
		# ------------------------------------------------------------
	)
)

SET_ZERO_TEMPERATURE = ActionGroup(
	id=uuid.uuid4(),
	title=ActionGroupNames.SET_ZERO_TEMPERATURE,
	actions=(
		# выделение номеров регистров (2, 300, 381, 383)
		MouseMoveAction(x=63, y=156),
		LeftMouseClickAction(),
		MouseMoveAction(x=63, y=201),
		LeftMouseClickAction(),
		MouseMoveAction(x=63, y=247),
		LeftMouseClickAction(),
		MouseMoveAction(x=63, y=293),
		LeftMouseClickAction(),

		PRESS_BTN_SURVEY,

		# СБРОС ЗНАЧЕНИЙ ПОКАЗАНИЙ ТЕМПЕРАТУРЫ ЧЕРЕЗ МАГАЗИН СОПРОТИВЛЕНИЯ
		# ------------------------------------------------------------
		CLICK_FIELD_REGISTER_ADDRESS,
		CLEAR_FIELD,
		WriteDataAction(data="300"),

		CLICK_FIELD_VALUE,
		CLEAR_FIELD,
		WriteDataAction(data="1"),

		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND),

		PRESS_BTN_WRITE,

		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND),

		REMOVE_HIGHTLIGHT_ALL_REGISTER,
		OFF_WARNING_MODAL,

		MouseMoveAction(x=62, y=181),
		LeftMouseClickAction(),
		MouseMoveAction(x=63, y=201),
		LeftMouseClickAction(),
		MouseMoveAction(x=59, y=338),
		LeftMouseClickAction(),
		MouseMoveAction(x=60, y=385),
		LeftMouseClickAction(),

		PRESS_BTN_SURVEY,

		CLICK_FIELD_VALUE,
		CLEAR_FIELD,
		WriteDataAction(data="2"),

		# ожидаем обратной связи от юзера
		# что он вставил провода в пины от магазина сопротивлений
		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND),

		PRESS_BTN_WRITE,

		# ожидаем обратной связи от юзера
		# что он вставил провода в пины от магазина сопротивлений
		AwaitClickKeyboard(key=NEXT_EVENT_KEYBIND),
		# ------------------------------------------------------------
	)
)

# -------------------------------------------------------------------


# Сценарии
# -------------------------------------------------------------------

RPA_CALIBRATION_SCENARIO = Scenario(
	id=uuid.uuid4(),
	title=ScenarioNames.CALIBRATION_PLATE,
	action_groups=(
		RoundRobinRepeaterActionGroup(
			repeat=12,
			action_groups=(
				MODE_BUS_START,
				SET_PROGRAMMING_MODE,
				SET_ZERO_TEMPERATURE,
				MODE_BUS_STOP,
			),
		),
	)
)

# -------------------------------------------------------------------
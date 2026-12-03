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
	AwaitUserAction,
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
)
from app.constants.config import (
	TIMEOUT_AFTER_STARTING_POPEN,
	TIMEOUT_AFTER_MOVE_MOUSE,
	TIMEOUT_AFTER_INJECT_REGISTER,
)

import uuid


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
		# выбор вкладки "Температура" 
		MouseMoveAction(x=333, y=102),
		LeftMouseClickAction(),

		# выделить все регистры(для опроса)
		MouseMoveAction(x=62, y=128),
		LeftMouseClickAction(),

		# нажатие на кнопку "опрос"
		MouseMoveAction(x=921, y=216),
		LeftMouseClickAction(),

		# проверяем, что есть контакт с платой
		# просто кликаем и копируем в БО версию прошивки
		# так как именно этот показатель стабилен
		MouseMoveAction(x=420, y=203),
		LeftMouseClickAction(),
		PressHotkeyAction(keys=("ctrl", "c")),
		AssertClipboardDataAction(assertion_value="0.0"),
		# ------------------------------------------------------------

		# ВВОД РЕГИСТРОВ 255, 319, 310
		# ------------------------------------------------------------
		# наведение, клик, отчистка и ввода
		# в поле "Адрес регистра"
		MouseMoveAction(x=874, y=267),
		LeftMouseClickAction(),
		PressKeyAction(key="backspace"),
		WriteDataAction(data="255"),

		# наведение, клик и ввода в поле "Значение"
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
		WriteDataAction(data="200"),

		# нажатие на кнопку "Запись"
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		# отчистка поля "Адрес регистра" и ввод
		MouseMoveAction(x=874, y=267),
		LeftMouseClickAction(),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="319"),

		# отчистка поля "Значения" и ввод данных
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
		# нужно нажать 2 раза, ибо упрется в запятую
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="0"),

		# нажатие на кнопку "Запись"
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		# отчистка поля "Адрес регистра" и ввод
		MouseMoveAction(x=874, y=267),
		LeftMouseClickAction(),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="310"),

		# отчистка поля "Значения" и ввод данных
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
		# нужно нажать 2 раза, ибо упрется в запятую
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="40"),

		# нажатие на кнопку "Запись"
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),

		Timeout(TIMEOUT_AFTER_INJECT_REGISTER),

		# убрать все выделенные регистры
		# это нужно чтобы не происходило конфликтов с другими группами действий
		MouseMoveAction(x=62, y=128),
		LeftMouseClickAction(),

		# после предыдущей операции всплывает окошко с предупреждением, что нет 
		# выделенных регистров для опроса. нужно нажать 'OK'
		MouseMoveAction(x=547, y=527),
		LeftMouseClickAction(),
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

		# нажатие на кнопку "опрос"
		MouseMoveAction(x=921, y=216),
		LeftMouseClickAction(),

		# СБРОС ЗНАЧЕНИЙ ПОКАЗАНИЙ ТЕМПЕРАТУРЫ ЧЕРЕЗ МАГАЗИН СОПРОТИВЛЕНИЯ
		# ------------------------------------------------------------
		# отчистка поля "Адрес регистра" и ввод
		MouseMoveAction(x=874, y=267),
		LeftMouseClickAction(),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="300"),

		# отчистка поля "Значения" и ввод данных
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
		# нужно нажать 2 раза, ибо упрется в запятую
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="1"),

		# ожидаем обратной связи от юзера
		# что он вставил провода в пины от магазина сопротивлений
		AwaitClickKeyboard(key="ctrl"),

		# нажатие на кнопку "Запись"
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),

		# ожидаем обратной связи от юзера
		# что температура сбросилась нормально
		AwaitClickKeyboard(key="ctrl"),

		# убрать все выделенные регистры
		# это нужно чтобы не происходило конфликтов с другими группами действий
		MouseMoveAction(x=62, y=128),
		LeftMouseClickAction(),

		# после предыдущей операции всплывает окошко с предупреждением, что нет 
		# выделенных регистров для опроса. нужно нажать 'OK'
		MouseMoveAction(x=547, y=527),
		LeftMouseClickAction(),

		MouseMoveAction(x=62, y=181),
		LeftMouseClickAction(),
		MouseMoveAction(x=63, y=201),
		LeftMouseClickAction(),
		MouseMoveAction(x=59, y=338),
		LeftMouseClickAction(),
		MouseMoveAction(x=60, y=385),
		LeftMouseClickAction(),

		# нажатие на кнопку "опрос"
		MouseMoveAction(x=921, y=216),
		LeftMouseClickAction(),

		# отчистка поля "Значения" и ввод данных
		MouseMoveAction(x=872, y=295),
		LeftMouseClickAction(),
		# нужно нажать 2 раза, ибо упрется в запятую
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		PressHotkeyAction(keys=("ctrl", "backspace")),
		WriteDataAction(data="2"),

		# ожидаем обратной связи от юзера
		# что он вставил провода в пины от магазина сопротивлений
		AwaitClickKeyboard(key="ctrl"),

		# нажатие на кнопку "Запись"
		MouseMoveAction(x=795, y=376),
		LeftMouseClickAction(),

		# ожидаем обратной связи от юзера
		# что он вставил провода в пины от магазина сопротивлений
		AwaitClickKeyboard(key="ctrl"),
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
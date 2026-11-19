from app.models import (
	Timeout,
	LeftMouseClickAction,
	RightMouseClickAction,
	MouseMoveAction,
	MouseScrollAction,
	WindowMoveAction,
	ChangeWindowSizeAction,
	ExeStartAction,
	ActionGroup,
	Scenario,
)
from app.constants.spacenames import (
	ActionGroupNames,
	RPA_CALIBRATION,
	ExeNames
)
from app.constants.config import (
	TIMEOUT_AFTER_STARTING_POPEN,
	TIMEOUT_AFTER_MOVE_MOUSE
)

import uuid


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


RPA_CALIBRATION_SCENARIO = Scenario(
	id=uuid.uuid4(),
	title=RPA_CALIBRATION,
	action_groups=(
		MODE_BUS_START,
	)
)

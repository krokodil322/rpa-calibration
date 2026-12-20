from app.objects import RPA_CALIBRATION_SCENARIO
from app.runtime.scenario_runner import ScenarioRunner
from app.constants.flags import Mode


flags = Mode.NULL
flags |= Mode.INTERACTIVE

runner = ScenarioRunner(
	scenario=RPA_CALIBRATION_SCENARIO,
	flags=flags
)
runner.run()




"""

->     ->     ->
[1, 2, 3, 4, 5, 6]


"""



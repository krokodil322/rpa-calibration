from app.objects import RPA_CALIBRATION_SCENARIO
from app.runtime.scenario_runner import ScenarioRunner



runner = ScenarioRunner(scenario=RPA_CALIBRATION_SCENARIO)
runner.run()



# mb_name = ExeNames.MODE_BUS_WINDOW_NAME

# starter = ExeStarter()
# starter.start(mb_name)

# win_ctrl = WindowController()
# ms_ctrl = MouseController()

# sleep(1)
# mb_win: Win32Window = win_ctrl.get_window_with_name(mb_name)

# win_ctrl.move_to(mb_win, 0, 0)
# sleep(1)

# win_ctrl.minimize(mb_win)
# sleep(1)

# win_ctrl.restore(mb_win)
# sleep(1)

# win_ctrl.resize_to(mb_win, 1000, 1000)
# sleep(1)

# ms_ctrl.move_to(0, 0)
# sleep(1)

# win_ctrl.close(mb_win)






"""
Необходимые для работы программы пути.
"""

import os


MODE_BUS_EXE_PATH = r"C:\мб\mb.exe"
PICKIT3_EXE_PATH = r"C:\Users\teminal1\Desktop\PICkit3_\PICkit3.exe"
NDS_TUNER_EXE_PATH = r"C:\Актуальнай ТЮНЕР\NDSTuner.exe"


if __name__ == "__main__":
	print(MODE_BUS_EXE_PATH, os.path.exists(MODE_BUS_EXE_PATH))
	print(PICKIT3_EXE_PATH, os.path.exists(PICKIT3_EXE_PATH))
	print(NDS_TUNER_EXE_PATH, os.path.exists(NDS_TUNER_EXE_PATH))


# Вывод должен быть таким:
	# C:\мб\mb.exe True
	# C:\Users\teminal1\Desktop\PICkit3_\PICkit3.exe True
	# C:\Актуальнай ТЮНЕР\NDSTuner.exe True
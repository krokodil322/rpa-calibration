from app.constants.spacenames import ExeNames
from app.constants.config import TIMEOUT_AFTER_STARTING_POPEN
from app.constants.paths import (
	MODE_BUS_EXE_PATH,
	PICKIT3_EXE_PATH,
	NDS_TUNER_EXE_PATH
)

from subprocess import Popen
from time import sleep
import os


class ExeStarter:
	"""
	Запускает экзешники через объект subprocess.Popen.
	Держит в своем пуле их объекты через
	dict[str, Popen], где str - это имя экзешника.
	Имена экзешников захардкожены в constants/spacenames.py
	"""

	# словарь, где пути экзешникам можно получить через имя экзешника.
	EXE_PATHS_BY_NAMES = {
		ExeNames.MODE_BUS_WINDOW_NAME: MODE_BUS_EXE_PATH,
		ExeNames.PICKIT3_WINDOW_NAME: PICKIT3_EXE_PATH,
		ExeNames.NDSTUNER_WINDOW_NAME: NDS_TUNER_EXE_PATH
	}

	def __init__(self) -> None:
		self.popens: dict[str, Popen] = {}

	@staticmethod
	def _validate_exe_name(popen: Popen, exe_name: str) -> None:
		if popen is None:
			raise KeyError(
				f"popen is None, exe_name={exe_name} not in self.popens of ExeStarter object."\
			)

	def _get_popen_by_exe_name(self, exe_name: str) -> Popen:
		popen: Popen | None = self.popens.get(exe_name)
		self._validate_exe_name(popen, exe_name)
		return popen

	def is_alive(self, exe_name: str) -> bool:
		"""
		Проверяет живой ли процесс под именем exe_name.
		"""
		popen: Popen = self._get_popen_by_exe_name(exe_name)
		return popen.poll() is None

	def start(self, exe_name: str) -> Popen:
		"""
		Запускает экзешник той программы, чьё имя было указано.
		Путь к экзешнику берет из словаря EXE_PATHS_BY_NAMES этого класса.

		Если имя такого экзешника отсутствует в данном словаре, выбивает
		ошибку KeyError.
		"""
		exe_path: str | None = self.EXE_PATHS_BY_NAMES.get(exe_name)
		
		if exe_path is None:
			raise KeyError(
				f"exe_path={None} by exe_name={exe_name} this name not found."
			)

		exe_dir = os.path.dirname(exe_path)
		# запускается автоматически после создания экзмепляра Popen
		self.popens[exe_name] = Popen([exe_path], cwd=exe_dir)

		# не знаю, но почему то это не работает как надо.
		# while not self.is_alive(exe_name):
		# 	pass

		# а вот это работает
		# к сожалению, не могу реализовать через Action
		# ибо Win32Window требуется извлечь сразу после вызовы метода ExeStarter.start().
		# боюсь, чтобы реализовать через Action нужно извлечение объекта Win32Window
		# заключать в отдельный Action, что по мне так бредово.
		sleep(TIMEOUT_AFTER_STARTING_POPEN)

		return self.popens[exe_name]

	def terminate(self, exe_name: str) -> None:
		"""
		Мягкое выключение экзешника. Если exe_name отсутствует
		в словаре self.popen - выбивает ошибку KeyError.
		"""
		popen: Popen = self._get_popen_by_exe_name(exe_name)
		popen.terminate()

	def kill(self, exe_name: str) -> None:
		"""
		Жесткое выключение экзешника. Если exe_name отсутствут
		в словаре self.popen - выбивает ошибку KeyError.
		"""
		popen: Popen = self._get_popen_by_exe_name(exe_name)
		popen.kill()


# пример использования
if __name__ == "__main__":
	MBE = MODE_BUS_EXE
	starter = ExeStarter()

	# запускам процесс
	starter.start(MBE)
	# мягко выключаем
	start.terminate(MBE)

	# если процесс не завершился - убиваем.
	if starter.is_alive(MBE):
		start.kill(MBE)


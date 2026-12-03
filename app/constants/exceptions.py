


class AssertionError(Exception):
	"""
	Полученные данные не совпали с ожидаемым результатом.
	Используется внутри модели AssertClipboardDataAction.
	"""
	pass


class MaxRetriesLimitExceeded(Exception):
	"""
	Когда превышен максимальный лимит повторных попыток
	перевыполнения действия.

	В файле constants/config.py в костанте MAX_RETRIES_ACTION
	указано максимальное кол-во перевыполнений действия.
	"""
	pass

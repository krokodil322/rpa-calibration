import pyperclip as pc



class Clipboard:
	def get_data(self) -> str:
		return pc.paste().strip()




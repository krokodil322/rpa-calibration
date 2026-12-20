Простой RPA Фреймфорк.

Главный запускающий файл: *main.py*
Файл для прописывания сценариев: *app\objects.py*
Конфиг: *app\constants\config.py*

Зависимости: requirements.txt

*pyautogui* - контроль мышкой
*pygetwindow* - контроль окнами программ
*keyboard* - контроль клавиатуры

Прицип работы:

Запускает экзешники рабочих программ, а именно:
*mb(mode-bus)*, *PICkit3*, *NDSTuner*.

Пути к данным экзешникам захардкожены в файле *constants\paths.py*
Запускаются они путем создания объекта subprocess.Popen через путь к экзешнику.

Дальнейшие манипуляции с окнами, осуществляются через модули перечисленные выше.


Описание API:
Описание API следует начать с иераррхии сущностей(объектов).

# Action
Самая низкоуровневая сущность в проекте - это наследники класса Action.
К таким действиям относятся:
1) Навсети мышку в указанный пиксель.
2) Нажать ЛКМ, либо ПКМ.
3) Нажать клавишу клавиатуры.
4) Нажать хоткей.
5) Запустить .exe.

Нейминг новым действиям давать не надо, они же были разданы под капотом.

Примеры создания:
```python
MouseMoveAction(x=333, y=102),
LeftMouseClickAction(),
```

## Список всех возможных объектов действий

### AwaitClickKeyboard

Ожидает нажатия указанной в аргументе клавиши от пользователя.
Программа не продолжит выполнять сценарий, пока эта клавиша не будет нажата.

Пример создания:
```python
AwaitClickKeyboard(key="alt")
```

Сразу хочу упомянуть об константах кнопок. Использовать строку "alt", "ctrl", то есть хардкодить имена клавиш крайне не рекомендуется.
Лучше прописать имя клавиши в файле *constants\config.py* в блоке с 
кнопками.

### Timeout

Просто вызывает сон программы(функцию sleep из time). Нужен для 
корректного перехода между действиями. Если при прописывании действий
замечаешь, что ОС не поспевает за скриптом и сценарий не складывается, то
это действие лучшее решение, что есть в программе.

```python
Timeout(0.5)
```

Хавает int | float, значение в секундах.

Упомяну по поводу хардкода значений задержек. В *constants\config.py* в блоке
с задержками уже есть значения, лучше использовать их, а, если прописывать
новые, то лучше это делать в этом файле, а после импортировать в objects.py.
Но хардкода, либо нехардкод - чисто на усмотрение пользователя.

### MouseMoveAction

Наводит курсор мыши по переданным координатам x, y. (НЕ КЛИКАЕТ!).

```python
MouseMoveAction(x=63, y=156)
```

### LeftMouseClickAction

Клик ЛКМ. 
~~~python
LeftMouseClickAction()
LeftMouseClickAction(x=63, y=156)
~~~

x, y - это координаты куда наводится курсор мышки перед кликом. Передавать необязательно, в таком случае мышка кликнет в том месте, где стоит курсор.

### RightMouseClickAction
Клик ПКМ. История та же, что и у LeftMouseClickAction.

### MouseScrollAction

Скролит колесиком мыши. Если передать отрицательное значение:
это равносильно движению колесику мыши вниз, а положительное - вверх.

```python
MouseScrollAction(value=-500)
MouseScrollAction(value=250)
```

При происывание сценарию, это значение следует подбирать вручную.

### WindowMoveAction

Передвигает окно программы(запущенного экзешника). x, y - координаты
пикселей куда переместится левый верхний угод окна программы.

```python
WindowMoveAction(x=0, y=0)
```

Данный объект удобно использовать чтобы окно программы занимало нужную
позицию. Существует вероятность, что окно программы во второй раз, n раз
не появится в том же месте, где в первый раз. А потому нужно фиксировать
позицию окна.

### ChangeWindowSizeAction

Изменить размер окна программы. row_size - ширина окна, 
col_size - высота окна.

```python
ChangeWindowSizeAction(row_size=1000, col_size=1000)
```

Вещь удобная. Нужен чтобы окно программы не занаимало все окно.

### WriteDataAction

Пишет данные в том месте, где есть фокус. 
Важно! Данный объект ничего не кликает, не захватывает фокус.
А потому перед этим объектом должен быть объект который этот фокус 
захватывает(клик мыши).

```python
WriteDataAction(data="200")
```

Передаваемые данные обязательно должны быть типа str.

### PressKeyAction

Нажать кнопку на клавиатуре.

```python
PressKeyAction(key="backspace")
```

### PressHotkeyAction

Нажать хоткей на клавиатуре.

```python
PressHotkeyAction(keys=("ctrl", "a"))
```

Обязательно перечислять имена клавиш через str в tuple.

### ExeStartAction
Запускает экзешник программы.

Добавление осуществляется таким образом:

1) Перед использованием обязательно следует указать путь к *.exe*
в файле *constants\paths*
2) В классе ExeNames в файле *constants\spacenames.py* 
   следует указать имя .exe которое Windows назначает
   это программе под капотом.

   1) Чтобы получить имя, следует запустить .exe вручную.
   2) В файле *app\lab\exps.py* следует вызывать функцию
      *print_all_windows_exe_titles*. И найти имя нужного окна
      методом исключения. То есть вызвать функцию до ручного
      запуска .exe, и скопировать вывод. Потом запустить
      вручную .exe и снова скопировать вывод. Новое имя
      и есть имя окна нужно программы.
3) В классе ExeStarter в словаре EXE_PATHS_BY_NAMES следует указать
   следующее: ExeNames.ИМЯ_КОТОРОЕ_НАЗНАЧАЕТ_ВИНДА: ПУТЬ_К_EXE.
   (не забывай про запятые).

Пока только такой геморный способ.

Пример использования:
```python
ExeStartAction(exe_name=ExeNames.MODE_BUS_WINDOW_NAME)
```

Хочу заметить, что объект subprocess.Popen в классе ExeStarter 
создается подобным образом:
```python
Popen([exe_path], cwd=exe_dir)
```

То есть передается *cwd*. Данные объект тестировался только на экзешниках
portable версий программ. Мне не известно как будут себя вести
программа с иными версиями.

### ExeStopAction

Выключить программу. ExeStarter сперва пытается сделать *terminate*,
если не выключается через время равное таймеру:

TIMEOUT_AFTER_TERMINATE_EXE

который прописан в *constants\config.py*, делает *kill* процесса.

```python
ExeStopAction(exe_name=ExeNames.MODE_BUS_WINDOW_NAME)
```

### AssertClipboardDataAction

Извлекает данные из буфера обмена винды в программу и сверяет
эти данные с переданными в этот объект значениями. 
Если значения совпадают, то ничего не происходит.
Если значения НЕ совпадают делает рейз AssertionError.
Этот рейз обрабатывается в ScenarioRunner'е который 
послыет в консоль сообщение об ошибке.

В ScenarioRunner реализована кривая система повторных попыток.
Она не работает потому что пока что еще не реализована история вызовов.
А потому, по сути, если данные объект(AssertClipboardDataAction)
делает рейз - падает вся программа, просто с сообщением от ScenarioRunner,
ибо система повторных попыток пока что бесполезна(это просто болванка)
для будущего.

Данные объект нужен для проверки ожидаемых значений.
Чисто в перспективе, в случае ошибки, программа должна
повторить предыдущую группу действий чтобы попытаться изменить
неблагоприятный результат.

А пока что, это довольно топорный объект.

Пример использования:
```python
AssertClipboardDataAction(assertion_value="0.0")
```


# Subgroup
Дальше идет сущность Subgroup - это единица выше классом, чем Action, которая подразумевает небольшой набор действий. Например: 

1) Скопировать данные в буфер обмена. Выделить данные и скопировать.
   2 действия - 2 хоткея.
2) Отчистить данные в поле. Также, как и прошлое.
3) Кликнуть на поле "Значение".
4) Кликнуть на поле "Адрес регистра".
5) И так далее.

API позволяет создавать такие группы и именовать их как угодно.
Важно соблюдать одну вещь: Если создаешь новый объект класса Subgroup,
следует ему дать имя не только в переменной, но в файле *constants\spacenames.py*
в классе SupgroupNames. И передать это новое имя в атрибут title нового объекта
Subgroup.

Само собой Subgroup не запрещает запихивать в себя много действий, если
этот самый Subgroup будет часто повторятся в ActionGroup(описание будет дальше). Если же Subgroup с большим кол-вом действий не будет повторяться, то
в таком случае Subgroup использовать бессмысленно, ибо его прямая задача -
избавиться от небольших повторяющихся действий который занимают 2 и более действий. Можно конечно промышлять другим стилем, где даже неповторяющиеся
блоки заключаются в Subgroup, это уже кому как удобно. 

Примеры создания:
```python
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
```

# ActionGroup
Следующая сущность - это ActionGroup. Его задача заключать
в себе по порядку объекты Action и Subgroup. Опять же не запрещено
использовать только одно(либо только Action, либо только Subgroup).
Ибо итератор ScenarioRunner умеет итерироваться по любой комбинации
по аннотации [Action | Subgroup, ...].

Нейминг новых ActionGroup имеет тот же принцип, что и все остальные сущности.
Нужно добавить в класс ActionGroupNames(*constants\spacenames.py*) имя
нового объекта.

Пример созданий:

```python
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
```


# Scenario
Самая высокоуровневая сущность проекта которая заключается в себе
все ActionGroups.

ScenarioRunner по очереди извлекает объекты ActionGroup и перебирает
их внутренности(вплоть до Action).

С неймингом история та же: ScenarioNames(*constants\spacenames.py*).

Пример использования:

```python
RPA_CALIBRATION_SCENARIO = Scenario(
	id=uuid.uuid4(),
	title=ScenarioNames.CALIBRATION_PLATE,
	action_groups=(
		MODE_BUS_START,
		SET_PROGRAMMING_MODE,
		SET_ZERO_TEMPERATURE,
		MODE_BUS_STOP,

	)
)
```

# Специальные объекты

Специальные объекты предназначены в первую очередь для удобства и 
сокращения объема кода.

Может сложиться ситуация когда нужно один и тотже action_group
следует выполнить больше 1-го разы. В случае с калибровкой плат - 12 раз.

То есть, условно, это бы выглядело так:
```python
RPA_CALIBRATION_SCENARIO = Scenario(
	id=uuid.uuid4(),
	title=ScenarioNames.CALIBRATION_PLATE,
	action_groups=(
		MODE_BUS_START,
		SET_PROGRAMMING_MODE,
		SET_ZERO_TEMPERATURE,
		MODE_BUS_STOP,
		MODE_BUS_START,
		SET_PROGRAMMING_MODE,
		SET_ZERO_TEMPERATURE,
		MODE_BUS_STOP,
		MODE_BUS_START,
		SET_PROGRAMMING_MODE,
		SET_ZERO_TEMPERATURE,
		MODE_BUS_STOP,
		... # и еще 9 раз
	)
)
```

Это занимает много места. Объекты ниже позволяют избежать такого дублирования.


## RoundRobinRepeaterActionGroup

Проще сразу объяснить, что он из себя представляет.

```
MODE_BUS_START, # A
SET_PROGRAMMING_MODE, # B 
SET_ZERO_TEMPERATURE, # C
```

Если его применить таким образом:

```python
RPA_CALIBRATION_SCENARIO = Scenario(
	id=uuid.uuid4(),
	title=ScenarioNames.CALIBRATION_PLATE,
	action_groups=(
		RoundRobinRepeaterActionGroup(
			repeat=12, # кол-во дублирований содержимого action_group
			action_groups=(
				MODE_BUS_START,
				SET_PROGRAMMING_MODE,
				SET_ZERO_TEMPERATURE,
				MODE_BUS_STOP,
			),
		),
	)
)
```

В объекте ScenarioRunner произведется линерализация объекта
RoundRobinRpeaterActionGroup таким образом:

```
ABCABCABCABCABCABCABCABCABCABCABCABC
```

То есть действия разложаться линейно. 

Сам объект RoundRobinRepeater не умеет производить такую линерализацию.
Он не обладает такими свойствами. Он лишь служит указателем для
ScenarioRunner который по своей собственной иструкции распаковывает
этот объект.

## SequentalRepeaterActionGroup

Расписывать этот объект, как и RoundRobinRepeater не вижу смысла.
Его суть в том, что он раскладывается немного в другом порядке.
Таким образом:

```
AAAAAAAAAAAABBBBBBBBBBBBCCCCCCCCCCCC
```

В сценарии калибровки этот объект пока не используется, но потенциально
может быть удобным в будущем.

Этот объект создается также как и RoundRobinRpeaterActionGroup. Следует
точно также указать в repeat кол-во повторений.

# Флаги

Флаги влияют на поведение программы.

Пока что, есть только один флаг: Mode.INTERACTIVE
Интерактивный режим в котором действия не выполняются
сами по себе, непрерывно, а требуют разрешения пользователя.
То есть, программа ожидает обратной связи от юзера в виде
нажатия на определенную клавишу.

Эту клавишу можно изменить в файле *app\constants\config.py*
в константе NEXT_EVENT_KEYBIND_IN_INTERACTIVE_MODE.



function task5() {
	var elem = document.getElementById('test5');
	alert(elem.value);
}

function task6() {
	var elem = document.getElementById('test6');
	elem.value = 'Ой, я поменял свой текст!';
}

function task7() {
	var elem = document.getElementById('test7');
	elem.src = '2.jpg';
}

function task8(elem) {
	alert(elem.value);
}

function task9(elem) {
	elem.value = 'Ой, я поменял текст!';
}

function task10(elem) {
	elem.value = 'Ой, а теперь еще раз поменял!';
}

function task11(elem) {
	elem.value = 'Ку-ку';
}

function task12(elem) {
	elem.value = 'О, теперь на меня больше не нажать!';
	elem.disabled = true;
}

function task13over(elem) {
	elem.src = '2.jpg';
}

function task13out(elem) {
	elem.src = '1.jpg';
}

function task14() {
	var elem = document.getElementById('test14');
	elem.style.color = 'red';
	elem.style.width = '300px';
}

function task15hide() {
	var elem = document.getElementById('test15');
	elem.style.display = 'none';
}

function task15show() {
	var elem = document.getElementById('test15');
	elem.style.display = 'inline-block';
}

function task16() {
	var elem = document.getElementById('test16');
	elem.value = 'Ой, я поменял свой текст и css!';
	elem.style.width = '300px';
	elem.style.height = '50px';
	elem.style.color = 'red';
	elem.style.borderRadius = '10px';
}

function task17block() {
	var block = document.getElementById('block17');
	var unblock = document.getElementById('unblock17');
	block.value = 'О, теперь на меня больше не нажать!';
	block.disabled = true;
	unblock.style.display = 'block';
}

function task17unblock() {
	var block = document.getElementById('block17');
	var unblock = document.getElementById('unblock17');
	block.value = 'О, на меня снова можно нажимать!';
	block.disabled = false;
	unblock.style.display = 'none';
}

function task18(elem) {
	elem.value = parseInt(elem.value) + 1;
}

function task19() {
	var elem = document.getElementById('test19');
	elem.value = 'Теперь я плаваю справа!';
	elem.style.cssFloat = 'right';
}

function task20() {
	var elem = document.getElementById('test20');
	elem.value = 'Мои css классы: ' + elem.className;
}

function task21() {
	var test1 = document.getElementById('test21_1');
	var test2 = document.getElementById('test21_2');
	var tmp = test1.value;
	test1.value = test2.value;
	test2.value = tmp;
}

function task22() {
	var test = document.getElementById('test22');
	var value = test.value;
	var result = document.getElementById('result22');
	result.value = value * value;
}

function task23() {
	var test = document.getElementById('test23');
	var value = test.value;
	if (value != '' && !isNaN(value)) {
		var result = document.getElementById('result23');
		result.value = value * value;
	} else {
		alert('Введено не число!');
	}
}

function task24(elem) {
	elem.disabled = true;
	elem.style.cursor = 'not-allowed';
}

function task25(text) {
	var input = document.getElementById('input25');
	input.value = input.value + text;
}

var buttons25 = '';
var znaki = ['+', '-', '/', '*'];
var cifry = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'];

for (var i = 0; i < znaki.length; i++) {
	buttons25 = buttons25 + '<input type="submit" onclick="task25(\'' + znaki[i] + '\')" value="Я добавлю ' + znaki[i] + '"><br>';
}

buttons25 = buttons25 + '<br><br>';

for (var i = 0; i < cifry.length; i++) {
	buttons25 = buttons25 + '<input type="submit" onclick="task25(\'' + cifry[i] + '\')" value="' + cifry[i] + '"><br>';
}

var sections = [
	{
		title: 'События через атрибуты',
		tasks: [
			{
				text: 'По нажатию на кнопку выводится алерт.',
				html: '<button onclick="alert(\'Привет!\')">Нажми на меня!</button>'
			},
			{
				text: 'Алерт выводится при наведении мыши на кнопку.',
				html: '<button onmouseover="alert(\'Привет!\')">Наведи на меня!</button>'
			},
			{
				text: 'Алерт выводится по двойному щелчку на кнопку.',
				html: '<button ondblclick="alert(\'Привет!\')">Двойной щелчок по мне!</button>'
			},
			{
				text: 'Алерт выводится когда мышь убрали с блока.',
				html: '<div style="height: 300px; width: 300px; border: 1px solid red;" onmouseout="alert(\'Привет!\')">Наведи на меня мышь - а потом убери!</div>'
			}
		]
	},
	{
		title: 'Метод getElementById и работа с атрибутами',
		tasks: [
			{
				text: 'По нажатию на кнопку выводится алертом текст из инпута.',
				html: '<input type="text" value="Ку-ку" id="test5"> <button onclick="task5()">Нажми на меня!</button>'
			},
			{
				text: 'По нажатию на кнопку меняется текст в инпуте.',
				html: '<input type="text" value="Ку-ку" id="test6" style="width: 300px;"> <button onclick="task6()">Нажми на меня!</button>'
			},
			{
				text: 'По нажатию на кнопку меняется картинка.',
				html: '<img src="1.jpg" width="150" id="test7"><br><button onclick="task7()">Нажми на меня!</button>'
			}
		]
	},
	{
		title: 'Работа с this',
		tasks: [
			{
				text: 'Когда кликаем в инпут, выводится алертом его текст (придется перезагрузить страницу после этого).',
				html: '<input type="text" value="Нажми на меня!" onfocus="task8(this)">'
			},
			{
				text: 'Когда кликаем в инпут, его текст меняется.',
				html: '<input type="text" value="Нажми на меня!" onfocus="task9(this)">'
			},
			{
				text: 'Когда кликаем в инпут, текст меняется, а когда выходим из инпута, меняется еще раз.',
				html: '<input type="text" value="Нажми на меня!" style="width: 400px;" onfocus="task9(this)" onblur="task10(this)">'
			},
			{
				text: 'Это input type="submit". По нажатию на него меняется его текст.',
				html: '<input type="submit" onclick="task11(this)" value="Нажми на меня!" style="width: 300px;">'
			},
			{
				text: 'Это input type="submit". По нажатию на него меняется текст и кнопка блокируется.',
				html: '<input type="submit" onclick="task12(this)" value="Нажми на меня!" style="width: 300px;">'
			},
			{
				text: 'Когда наводим мышь на картинку, она меняется на другую, когда убираем - возвращается обратно.',
				html: '<img src="1.jpg" width="150" onmouseover="task13over(this)" onmouseout="task13out(this)">'
			}
		]
	},
	{
		title: 'Работа с CSS',
		tasks: [
			{
				text: 'По нажатию на кнопку у инпута меняется цвет текста и ширина.',
				html: '<input type="text" value="Ку-ку" id="test14"> <button onclick="task14()">Нажми на меня!</button>'
			},
			{
				text: 'Первая кнопка прячет инпут, вторая показывает.',
				html: '<input type="text" value="Ку-ку" id="test15"> <button onclick="task15hide()">Нажми на меня!</button> <button onclick="task15show()">Нажми потом на меня!</button>'
			}
		]
	},
	{
		title: 'Задачи',
		tasks: [
			{
				text: 'По нажатию на кнопку у инпута меняется текст, ширина, высота, цвет и скругление углов.',
				html: '<input type="text" value="Ку-ку" id="test16" style="width: 100px;"><br><br><button onclick="task16()">Нажми на меня!</button>'
			},
			{
				text: 'Это input type="submit". По нажатию на него он блокируется и появляется вторая кнопка, которая его разблокирует.',
				html: '<input type="submit" onclick="task17block()" value="Нажми на меня!" id="block17" style="width: 300px; margin-bottom: 20px;"> <input type="submit" onclick="task17unblock()" value="Нажми чтобы отблокировать элемент" style="display: none; margin-bottom: 20px;" id="unblock17">'
			},
			{
				text: 'Кнопка считает кол-во нажатий по ней.',
				html: '<input type="submit" onclick="task18(this)" value="0" style="width: 300px;">'
			},
			{
				text: 'По нажатию на кнопку у инпута меняется текст и он плывет вправо.',
				html: '<input type="text" value="Ку-ку" id="test19" style="width: 300px;"> <button onclick="task19()">Нажми на меня!</button>'
			},
			{
				text: 'По нажатию на кнопку в инпут выводятся css классы этого инпута.',
				html: '<input type="text" value="Ку-ку" id="test20" class="eee www ddd" style="width: 300px;"> <button onclick="task20()">Нажми на меня!</button>'
			}
		]
	},
	{
		title: 'Закрепление пройденного',
		tasks: [
			{
				text: 'По нажатию на кнопку два инпута меняются текстом друг с другом.',
				html: '<input type="text" value="Привет!" id="test21_1" style="width: 100px;"> <input type="text" value="Пока!" id="test21_2" style="width: 100px;"> <button onclick="task21()">Нажми на меня!</button>'
			},
			{
				text: 'По нажатию на кнопку в нижнем инпуте появится квадрат числа из верхнего инпута.',
				html: '<input type="text" value="" placeholder="Введите число!" id="test22" style="width: 200px;"> <input id="result22" value="Здесь появится результат." disabled style="width: 200px;"> <button onclick="task22()">Нажми на меня!</button>'
			},
			{
				text: 'Так же как в прошлой, но если введено не число - показывается ошибка.',
				html: '<input type="text" value="" placeholder="Введите число!" id="test23" style="width: 200px;"><br><br><input id="result23" value="Здесь появится результат." disabled style="width: 200px;"><br><br><button onclick="task23()">Нажми на меня!</button>'
			},
			{
				text: 'По нажатию на кнопку она блокируется и у нее меняется курсор.',
				html: '<input type="submit" onclick="task24(this)" value="Нажми на меня!" style="width: 200px;">'
			},
			{
				text: 'Каждая кнопка добавляет свой символ в инпут.',
				html: '<input type="text" value="" id="input25" style="width: 200px;"><br><br>' + buttons25
			}
		]
	}
];

var app = document.getElementById('app');
var number = 1;

var h1 = document.createElement('h1');
h1.innerHTML = 'лр10 практическая часть жуковский';
app.appendChild(h1);

for (var i = 0; i < sections.length; i++) {
	var h2 = document.createElement('h2');
	h2.innerHTML = sections[i].title;
	app.appendChild(h2);

	for (var j = 0; j < sections[i].tasks.length; j++) {
		var task = sections[i].tasks[j];
		var div = document.createElement('div');
		div.innerHTML = '<h3>Задача ' + number + '</h3><p>' + task.text + '</p>' + task.html + '<hr>';
		app.appendChild(div);
		number++;
	}
}

function getDivisors(a) {
    divs = []
    for (var i = 1; i <= a; i++) {
        if (a % i == 0) {
            divs.push(i)
        }
    }
    return divs
}

b = Number(prompt("Введите число"))

alert(`Массив делителей числа: ${getDivisors(b)}`)

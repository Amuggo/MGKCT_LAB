var n = 1000;
var num = 0;
while (n > 50) {
    n /= 2;
    num++;
}
alert(`Получилось число ${n} после ${num} итераций`);
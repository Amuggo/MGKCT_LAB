// function repeat(str = "", n = 2) {
//     let res = "";
//     for (let i = 0; i < n; i++) {
//         res += str;
//     }
//     return res;
// }
// alert(repeat("ua", 3));

// function rgb(r = 0, g = 0, b = 0) {
//     let str = `rgb(${r}, ${g}, ${b})`;
//     return str;
// }
// alert(rgb(23, 115));

// function operation(m, n, o) {
//     switch(o) {
//         case '+':
//             return m + n;
//         case '-':
//             return m - n;
//         case '*':
//             return m * n;
//         case '/':
//             return m / n;
//         default:
//             return "Неведома сия операция";
//     }
// }
// alert (operation(1, 5, '+'));

function mul(n, m) {
   return n*m;
}

function m(n, m) {
    return mul(n, m);
}

function a(com) {
    alert(com);
}

a(m(2, 3));
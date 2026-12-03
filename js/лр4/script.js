const obj = {ru:["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"], en: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]};

let lang = prompt("ru или en");
let day = prompt("день недели от 1 до 7");

alert(obj[lang][day-1]);
arr = [42, 67, 92, 27, 52]
invArr = []

for (i = arr.length - 1; i >= 0; i--){
    invArr.push(arr[i])
}

alert(`Массив: ${arr}
Обратный массив: ${invArr}`)

let num = 31;
function check(n) {
    for (let i = 2; i < n; i++) {
        return true;
    }
    return false;
}
if (check(num)) {
    alert("false");
} else alert ("true");

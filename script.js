```javascript
function showMessage() {
    alert("Welcome to Plastic Waste Management System!");
}

function calculateWaste() {
    let waste = document.getElementById("wasteAmount").value;

    if (waste === "" || waste <= 0) {
        alert("Please enter a valid plastic waste amount.");
    } else {
        document.getElementById("result").innerHTML =
            "You have collected " + waste + " kg of plastic waste!";
    }
}
```

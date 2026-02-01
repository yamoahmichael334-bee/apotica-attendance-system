function checkin() {
    fetch("http://localhost:5000/checkin", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            name: document.getElementById("name").value,
            student_id: document.getElementById("student_id").value
        })
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}

function loadRecords() {
    fetch("http://localhost:5000/records")
    .then(res => res.json())
    .then(data => {
        let list = document.getElementById("records");
        list.innerHTML = "";
        data.forEach(r => {
            let li = document.createElement("li");
            li.innerText = `${r[0]} | ${r[1]} | ${r[2]}`;
            list.appendChild(li);
        });
    });
}

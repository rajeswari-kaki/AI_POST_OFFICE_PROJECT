function findPostOffice() {

    let pincode = document.getElementById("pincode").value;

    if (pincode === "") {
        alert("Please enter pincode");
        return;
    }

    fetch("/find", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "pincode=" + pincode
    })
    .then(response => response.json())
    .then(data => {

        let resultDiv = document.getElementById("result");
        resultDiv.innerHTML = "";

        if (data.mismatch) {
            resultDiv.innerHTML += `
                <div style="background:#ffe5e5;padding:10px;margin-bottom:10px;">
                    <b>Pincode Mismatch Detected</b>
                </div>`;
        }

        data.recommended.forEach(po => {
            resultDiv.innerHTML += `
                <div style="background:white;padding:10px;margin-bottom:10px;border:1px solid #ccc;">
                    <b>${po.name}</b><br>
                    Pincode: ${po.pincode}<br>
                    Distance: ${po.distance} km
                </div>`;
        });
    });
}

async function extractData() {

    const text = document.getElementById("inputText").value;

    if (text.trim() === "") {
        alert("Please enter some text.");
        return;
    }

    const response = await fetch("/extract", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text
        })
    });

    const data = await response.json();

    document.getElementById("output").textContent =
        JSON.stringify(data, null, 4);
}
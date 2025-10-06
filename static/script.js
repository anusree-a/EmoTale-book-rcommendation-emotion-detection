async function getRecommendations() {
    const text = document.getElementById("userInput").value;
    const response = await fetch("/recommend", {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({text})
    });
    const data = await response.json();
    const recList = document.getElementById("recommendations");
    recList.innerHTML = "";
    data.recommendations.forEach(title => {
        const li = document.createElement("li");
        li.textContent = title;
        recList.appendChild(li);
    });
}

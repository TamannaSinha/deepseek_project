const apiUrl = "http://localhost:8000/analyze";

document.getElementById("analyzeText").addEventListener("click", async () => {
  const text = document.getElementById("textInput").value;
  const resp = await fetch(apiUrl, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({mode: "text", text})
  });
  const data = await resp.json();
  document.getElementById("result").textContent = JSON.stringify(data, null, 2);
});

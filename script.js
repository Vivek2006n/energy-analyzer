let energyData = null;

document.getElementById('jsonUpload').addEventListener('change', function(e) {
    const reader = new FileReader();
    reader.onload = function(e) {
        energyData = JSON.parse(e.target.result);
        alert("JSON loaded!");
    };
    reader.readAsText(e.target.files[0]);
});

function generateHeatmap() {
    const code = document.getElementById("codeInput").value;
    const container = document.getElementById("heatmapContainer");
    const warningsList = document.getElementById("warningsList");

    if (!code || !energyData) {
        alert("Paste code + upload JSON");
        return;
    }

    warningsList.innerHTML = "";
    energyData.warnings.forEach(w => {
        let li = document.createElement("li");
        li.textContent = w;
        warningsList.appendChild(li);
    });

    const maxScore = Math.max(...Object.values(energyData.scores), 1);

    container.innerHTML = "";
    const lines = code.split("\n");

    lines.forEach((line, i) => {
        let score = energyData.scores[`line_${i+1}`] || 0;
        let ratio = score / maxScore;
        let color = `hsl(${(1-ratio)*120}, 80%, 30%)`;

        let div = document.createElement("div");
        div.className = "code-line";
        div.style.background = score ? color : "transparent";
        div.textContent = `${i+1}: ${line}`;

        container.appendChild(div);
    });
}
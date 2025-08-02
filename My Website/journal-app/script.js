document.getElementById('save-journal').addEventListener('click', function () {
    let entry = document.getElementById('journal-entry').value;

    if (entry.trim() === "") {
        alert("Please write something before saving.");
        return;
    }

    localStorage.setItem("journalEntry", entry);
    alert("Journal entry saved!");
});

window.onload = function () {
    let savedEntry = localStorage.getItem("journalEntry");
    if (savedEntry) {
        document.getElementById('journal-entry').value = savedEntry;
    }
};

document.getElementById('analyze-sentiment').addEventListener('click', function () {
    let entry = document.getElementById('journal-entry').value;

    if (entry.trim() === "") {
        alert("Please write something before analyzing sentiment.");
        return;
    }

    
    fetch('http://localhost:5000/analyze_sentiment', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ text: entry })
    })
    .then(response => response.json())
    .then(data => {
       
        console.log("Sentiment Analysis Result:", data.sentiment);
        document.getElementById('sentiment-result').innerText = "Mood Score: " + data.sentiment;
    })
    .catch(error => {
        console.error('Error:', error);
    });
});

document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('questionnaireForm');
    const resultDiv = document.getElementById('predict');

    form.addEventListener('submit', function (event) {
        event.preventDefault(); 

        const formData = new FormData(form);

        fetch('http://localhost:5000/predict', {
            method: 'POST',
            body: formData
        })
        .then(response => response.text())
        .then(data => {
        
            resultDiv.innerHTML = data;
        })
        .catch(error => {
            resultDiv.innerHTML = 'Error: ' + error;
        });
    });
});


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

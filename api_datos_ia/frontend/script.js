document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const submitBtn = document.getElementById('submitBtn');
    const btnText = form.querySelector('.btn-text');
    const loader = form.querySelector('.loader');
    const resultCard = document.getElementById('resultCard');
    const predictionStatus = document.getElementById('predictionStatus');
    const probValue = document.getElementById('probValue');
    const progressBar = document.getElementById('progressBar');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Obtener valores
        const payload = {
            feature_1: parseFloat(document.getElementById('feature_1').value),
            feature_2: parseFloat(document.getElementById('feature_2').value),
            feature_3: parseFloat(document.getElementById('feature_3').value),
            feature_4: parseFloat(document.getElementById('feature_4').value),
        };

        // UI de carga
        btnText.textContent = 'Analizando...';
        loader.classList.remove('hidden');
        submitBtn.disabled = true;
        resultCard.classList.add('hidden');

        try {
            // Llamar a nuestra API
            const response = await fetch('http://localhost:8000/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                throw new Error(`Error en la API: ${response.status}`);
            }

            const data = await response.json();
            
            // Mostrar resultados
            displayResults(data.prediction, data.probability);

        } catch (error) {
            console.error('Error:', error);
            alert('Hubo un error al comunicarse con el modelo IA. Verifica que el servidor (Docker) esté corriendo.');
        } finally {
            // Restaurar botón
            btnText.textContent = 'Consultar al Modelo IA';
            loader.classList.add('hidden');
            submitBtn.disabled = false;
        }
    });

    function displayResults(prediction, probability) {
        resultCard.classList.remove('hidden');
        
        // Reset classes
        predictionStatus.className = 'prediction-status';
        
        // Configurar UI de acuerdo a la predicción (1 = Aprobado, 0 = Rechazado para este caso de uso)
        if (prediction === 1) {
            predictionStatus.textContent = '¡Crédito Pre-aprobado!';
            predictionStatus.classList.add('status-approved');
        } else {
            predictionStatus.textContent = 'Crédito Rechazado';
            predictionStatus.classList.add('status-rejected');
        }

        // Animar la barra de probabilidad (convertir a porcentaje)
        const percent = Math.round(probability * 100);
        
        // Timeout pequeno para que la animacion css se ejecute al cambiar de width 0 a N
        setTimeout(() => {
            progressBar.style.width = `${percent}%`;
            
            // Animar números del porcentaje
            animateValue(probValue, 0, percent, 1000);
        }, 50);
    }
    
    // Función para animar el conteo de números
    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            // Función de easing out
            const easeOutQuart = 1 - Math.pow(1 - progress, 4);
            const currentVal = Math.floor(easeOutQuart * (end - start) + start);
            
            obj.innerHTML = `${currentVal}%`;
            
            if (progress < 1) {
                window.requestAnimationFrame(step);
            }
        };
        window.requestAnimationFrame(step);
    }
});

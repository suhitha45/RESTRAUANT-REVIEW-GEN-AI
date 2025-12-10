// main.js
async function analyzeReview(e) {
  e.preventDefault();
  const input = document.getElementById('review-input');
  const text = input.value.trim();
  if (!text) return;

  const resultCard = document.getElementById('result-card');
  const labelEl = document.getElementById('prediction-label');
  const explainEl = document.getElementById('prediction-explain');

  // show loading
  labelEl.textContent = 'Analyzing...';
  explainEl.textContent = '';
  resultCard.classList.remove('hidden');

  try {
    const resp = await fetch('/api/analyze', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({review: text})
    });
    if (!resp.ok) throw new Error('Server error ' + resp.status);
    const data = await resp.json();
    // Expecting: { prediction: "Liked", explanation: "..." }
    labelEl.textContent = data.prediction || data.label || 'Unknown';
    explainEl.textContent = data.explanation || data.reason || '';
  } catch (err) {
    labelEl.textContent = 'Error';
    explainEl.textContent = err.message;
  }
  return false;
}

function clearResult(){
  document.getElementById('review-input').value = '';
  const rc = document.getElementById('result-card');
  rc.classList.add('hidden');
}

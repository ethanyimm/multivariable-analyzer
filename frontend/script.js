// Point this to your backend
const API_BASE = "http://127.0.0.1:8000";

async function analyze() {
  const expr = document.getElementById('func').value.trim();
  if (!expr) {
    alert("Please enter a function, e.g., x**2 + y**2");
    return;
  }

  try {
    const res = await fetch(`${API_BASE}/analyze`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ expression: expr })
    });

    if (!res.ok) throw new Error(`Server error: ${res.status}`);
    const data = await res.json();
    document.getElementById('output').textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    console.error(err);
    alert("Failed to analyze function. Check console for details.");
  }
}

async function plot() {
  const expr = document.getElementById('func').value.trim();
  if (!expr) {
    alert("Please enter a function, e.g., x**2 + y**2");
    return;
  }

  try {
    const res = await fetch(`${API_BASE}/plot`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ expression: expr })
    });

    if (!res.ok) throw new Error(`Server error: ${res.status}`);
    const data = await res.json();

    document.getElementById('surfaceImg').src = `data:image/png;base64,${data.surface}`;
    document.getElementById('contourImg').src = `data:image/png;base64,${data.contour}`;
  } catch (err) {
    console.error(err);
    alert("Failed to plot function. Check console for details.");
  }
}
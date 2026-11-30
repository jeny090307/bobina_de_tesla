// Bobina de Tesla — app.js
// 1) Calculadora Vs/Vp = Ns/Np   2) Registro de pruebas (API SQLite o localStorage)   3) Buscador

const $ = (id) => document.getElementById(id);

// --- Calculadora ---
const calc = $('calc');
if (calc) {
  calc.addEventListener('submit', (e) => {
    e.preventDefault();
    const ns = parseFloat($('ns').value);
    const np = parseFloat($('np').value);
    const vp = parseFloat($('vp').value);
    const out = $('calc-result');
    if (!ns || !np || !vp || np <= 0) {
      out.textContent = 'Revisa los valores: todos deben ser mayores que cero.';
      return;
    }
    const vs = (ns / np) * vp;
    out.textContent = `Con Ns = ${ns}, Np = ${np} y Vp = ${vp} V, el voltaje teórico es Vs = ${vs.toFixed(0)} V (relación ${ (ns / np).toFixed(1) }). Recuerda: es el valor ideal, el real es menor.`;
  });
}

// --- Registro de pruebas ---
const API = '/api/pruebas';
const tbody = document.querySelector('#tabla-pruebas tbody');
const msg = $('prueba-msg');

function fila(p, i) {
  const tr = document.createElement('tr');
  tr.innerHTML = `<td>${i + 1}</td><td>${p.fecha || ''}</td><td>${p.np}</td><td>${p.voltaje}</td><td>${p.distancia_cm ?? ''}</td><td>${p.resultado}</td><td>${p.observacion || ''}</td>`;
  return tr;
}

async function cargarPruebas() {
  if (!tbody) return;
  let datos = [];
  try {
    const r = await fetch(API);
    if (r.ok) datos = await r.json();
    else throw new Error('sin API');
  } catch {
    datos = JSON.parse(localStorage.getItem('pruebas-tesla') || '[]');
  }
  tbody.innerHTML = '';
  datos.forEach((p, i) => tbody.appendChild(fila(p, i)));
}

const form = $('form-prueba');
if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const prueba = {
      np: parseInt($('f-np').value, 10),
      voltaje: parseFloat($('f-v').value),
      distancia_cm: $('f-dist').value === '' ? null : parseFloat($('f-dist').value),
      resultado: $('f-res').value,
      observacion: $('f-obs').value.trim(),
    };
    try {
      const r = await fetch(API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(prueba),
      });
      if (!r.ok) throw new Error('sin API');
      msg.textContent = 'Prueba guardada en la base de datos (SQLite).';
    } catch {
      const prev = JSON.parse(localStorage.getItem('pruebas-tesla') || '[]');
      prev.push({ ...prueba, fecha: new Date().toISOString().slice(0, 10) });
      localStorage.setItem('pruebas-tesla', JSON.stringify(prev));
      msg.textContent = 'Prueba guardada en tu navegador (sin servidor). Para guardarla en la base de datos, corre el servidor: python backend/server.py';
    }
    form.reset();
    $('f-np').value = 3;
    $('f-v').value = 9;
    cargarPruebas();
  });
  cargarPruebas();
}

// --- Buscador ---
const q = $('q');
if (q) {
  q.addEventListener('input', () => {
    const texto = q.value.trim().toLowerCase();
    document.querySelectorAll('main p, main li').forEach((el) => {
      // Quitar resaltado previo
      el.innerHTML = el.textContent;
      if (texto.length > 2 && el.textContent.toLowerCase().includes(texto)) {
        const re = new RegExp(`(${texto.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
        el.innerHTML = el.textContent.replace(re, '<mark>$1</mark>');
      }
    });
  });
}

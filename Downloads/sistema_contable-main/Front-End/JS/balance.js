// ============================================================
// balance.js — Balance de Comprobación (balance.html)
// Conectado a GET /balance?mes=&anio=
// ============================================================

const tabla       = document.getElementById("tabla-balance");
const btnGenerar  = document.getElementById("btnGenerar");
const periodoEl   = document.getElementById("periodo");
const totalDebeEl = document.getElementById("totalDebe");
const totalHaberEl= document.getElementById("totalHaber");
const estadoEl    = document.getElementById("estadoBalance");


// ============================================================
// GENERAR BALANCE
// ============================================================

btnGenerar?.addEventListener("click", async () => {
    const periodo = periodoEl.value;  // formato: "YYYY-MM"

    let mes, anio;

    if (periodo) {
        [anio, mes] = periodo.split("-").map(Number);
    } else {
        const hoy = new Date();
        mes  = hoy.getMonth() + 1;
        anio = hoy.getFullYear();
    }

    btnGenerar.disabled     = true;
    btnGenerar.textContent  = "Generando...";

    try {
        const data = await apiFetch(`/balance?mes=${mes}&anio=${anio}`);
        renderBalance(data);
    } catch (e) {
        alert("❌ Error al generar balance: " + e.message);
    } finally {
        btnGenerar.disabled    = false;
        btnGenerar.textContent = "Generar Balance";
    }
});


// ============================================================
// RENDERIZAR
// ============================================================

function renderBalance(data) {
    tabla.innerHTML = "";

    const detalle = data.detalle ?? [];

    if (!detalle.length) {
        tabla.innerHTML = `<tr><td colspan="4" class="text-muted text-center">Sin movimientos registrados</td></tr>`;
        totalDebeEl.textContent  = "0.00";
        totalHaberEl.textContent = "0.00";
        estadoEl.className = "alert alert-warning";
        estadoEl.textContent = "No hay datos para el período seleccionado";
        return;
    }

    detalle.forEach(item => {
        const fila = document.createElement("tr");
        fila.innerHTML = `
            <td>${item.cod_cuenta}</td>
            <td>${item.nombre_cuenta}</td>
            <td class="text-end">${(item.debe ?? 0).toFixed(2)}</td>
            <td class="text-end">${(item.haber ?? 0).toFixed(2)}</td>
        `;
        tabla.appendChild(fila);
    });

    totalDebeEl.textContent  = (data.total_debe  ?? 0).toFixed(2);
    totalHaberEl.textContent = (data.total_haber ?? 0).toFixed(2);

    if (data.cuadrado) {
        estadoEl.className   = "alert alert-success";
        estadoEl.textContent = `✔ Balance CUADRADO — Período: ${data.periodo}`;
    } else {
        estadoEl.className   = "alert alert-danger";
        estadoEl.textContent = `✖ Balance DESCUADRADO — Período: ${data.periodo} | Diferencia: S/ ${Math.abs((data.total_debe ?? 0) - (data.total_haber ?? 0)).toFixed(2)}`;
    }
}


// ============================================================
// INICIO — cargar balance del mes actual
// ============================================================

async function init() {
    const hoy  = new Date();
    const mes  = hoy.getMonth() + 1;
    const anio = hoy.getFullYear();

    try {
        const data = await apiFetch(`/balance?mes=${mes}&anio=${anio}`);
        renderBalance(data);
    } catch (e) {
        console.error("Balance inicial:", e.message);
    }
}

document.addEventListener("DOMContentLoaded", init);

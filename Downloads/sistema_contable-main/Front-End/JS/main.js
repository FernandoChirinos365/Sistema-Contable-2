// ============================================================
// main.js — Dashboard (index.html)
// Conectado a GET /diario (resumen) y GET /health
// ============================================================

async function cargarDashboard() {
    try {
        // Verificar que el backend esté activo
        const health = await apiFetch("/health");
        const estadoBD = document.getElementById("estadoBalance");

        if (health.bd !== "conectada") {
            estadoBD.textContent = "BD Desconectada";
            estadoBD.classList.add("text-danger");
            mostrarAlerta("⚠️ La base de datos no está conectada. Verifica SQL Server.", "danger");
            return;
        }

        // Obtener resumen del libro diario
        const data = await apiFetch("/diario");
        const resumen = data.resumen || {};

        document.getElementById("totalAsientos").textContent = data.total_registros ?? 0;
        document.getElementById("totalDebe").textContent =
            "S/ " + (resumen.total_debe ?? 0).toFixed(2);
        document.getElementById("totalHaber").textContent =
            "S/ " + (resumen.total_haber ?? 0).toFixed(2);

        if (resumen.cuadrado) {
            estadoBD.textContent = "Cuadrado ✔";
            estadoBD.classList.add("text-success");
        } else {
            estadoBD.textContent = "No Cuadrado ✖";
            estadoBD.classList.add("text-danger");
        }

    } catch (e) {
        mostrarAlerta("❌ No se pudo conectar al backend. ¿Está corriendo app.py?", "danger");
        console.error(e);
    }
}

function mostrarAlerta(mensaje, tipo = "warning") {
    const div = document.createElement("div");
    div.className = `alert alert-${tipo} mt-3`;
    div.textContent = mensaje;
    document.querySelector(".container").prepend(div);
}

document.addEventListener("DOMContentLoaded", cargarDashboard);

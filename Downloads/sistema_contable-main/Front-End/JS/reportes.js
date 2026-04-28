// ============================================================
// reportes.js — Reportes (reportes.html)
// Conectado a GET /exportar/excel y GET /exportar/pdf
// ============================================================

const tipoPeriodo = document.getElementById("tipoPeriodo");
const fechaInicio = document.getElementById("fechaInicio");
const fechaFin    = document.getElementById("fechaFin");
const btnGenerar  = document.getElementById("btnGenerarReportes");


// ============================================================
// DESCARGAR ARCHIVO DESDE EL BACKEND
// ============================================================

async function descargarArchivo(url, nombreArchivo) {
    try {
        const res = await fetch("http://localhost:8000" + url);
        if (!res.ok) throw new Error(`Error ${res.status}`);

        const blob = await res.blob();
        const link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = nombreArchivo;
        link.click();
        URL.revokeObjectURL(link.href);
    } catch (e) {
        alert("❌ Error al descargar: " + e.message);
    }
}


// ============================================================
// MAPEO: nombre del reporte → parámetro de la API
// ============================================================

const MAPA_TABLAS = {
    "Libro Diario"                  : "diario",
    "Libro Mayor"                   : "mayor",
    "Balance de Comprobación"       : "balance",
    "Estado de Resultados"          : "resultados",
    "Estado de Situación Financiera": "situacion",
};


// ============================================================
// GENERAR TODOS LOS REPORTES (muestra confirmación)
// ============================================================

btnGenerar?.addEventListener("click", () => {
    if (!fechaInicio.value || !fechaFin.value) {
        alert("Seleccione un rango de fechas antes de generar.");
        return;
    }
    alert(
        `Reportes listos para exportar\n` +
        `Período: ${tipoPeriodo.value}\n` +
        `Desde: ${fechaInicio.value}  Hasta: ${fechaFin.value}\n\n` +
        `Usa los botones "Exportar PDF" o "Exportar Excel" en cada reporte.`
    );
});


// ============================================================
// BOTONES EXPORTAR PDF
// ============================================================

document.querySelectorAll(".btn-danger").forEach(btn => {
    btn.addEventListener("click", async () => {
        if (!fechaInicio.value || !fechaFin.value) {
            alert("Seleccione un rango de fechas antes de exportar.");
            return;
        }

        const h5 = btn.closest(".card-body")?.querySelector("h5");
        const nombreReporte = h5?.textContent?.trim() ?? "";
        const tabla = MAPA_TABLAS[nombreReporte];

        if (!tabla) {
            alert("No se reconoció el reporte: " + nombreReporte);
            return;
        }

        btn.disabled    = true;
        btn.textContent = "Descargando...";

        await descargarArchivo(
            `/exportar/pdf?tablas=${tabla}`,
            `${tabla}_${fechaInicio.value}_${fechaFin.value}.pdf`
        );

        btn.disabled    = false;
        btn.textContent = "Exportar PDF";
    });
});


// ============================================================
// BOTONES EXPORTAR EXCEL
// ============================================================

document.querySelectorAll(".btn-success").forEach(btn => {
    btn.addEventListener("click", async () => {
        if (!fechaInicio.value || !fechaFin.value) {
            alert("Seleccione un rango de fechas antes de exportar.");
            return;
        }

        const h5 = btn.closest(".card-body")?.querySelector("h5");
        const nombreReporte = h5?.textContent?.trim() ?? "";
        const tabla = MAPA_TABLAS[nombreReporte];

        if (!tabla) {
            alert("No se reconoció el reporte: " + nombreReporte);
            return;
        }

        btn.disabled    = true;
        btn.textContent = "Descargando...";

        await descargarArchivo(
            `/exportar/excel?tablas=${tabla}`,
            `${tabla}_${fechaInicio.value}_${fechaFin.value}.xlsx`
        );

        btn.disabled    = false;
        btn.textContent = "Exportar Excel";
    });
});

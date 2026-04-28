// ============================================================
// diario.js — Libro Diario (diario.html)
// Conectado a POST /interpretar y GET /diario
// ============================================================

const inputArchivo  = document.getElementById("archivoInput");
const previewImage  = document.getElementById("previewImage");
const previewPdf    = document.getElementById("previewPdf");
const previewAudio  = document.getElementById("previewAudio");
const fileInfo      = document.getElementById("fileInfo");
const btnGuardar    = document.getElementById("btnGuardar");
const tablaPartidas = document.getElementById("tabla-partidas");
const totalDebeEl   = document.getElementById("totalDebe");
const totalHaberEl  = document.getElementById("totalHaber");

let asientosPendientes = [];  // guardados tras interpretar


// ============================================================
// PREVIEW UNIVERSAL
// ============================================================

if (inputArchivo) {
    inputArchivo.addEventListener("change", () => {
        const file = inputArchivo.files[0];

        previewImage.classList.add("d-none");
        previewPdf.classList.add("d-none");
        previewAudio.classList.add("d-none");
        fileInfo.textContent = "";

        if (!file) return;

        const type = file.type;

        if (type.startsWith("image/")) {
            const reader = new FileReader();
            reader.onload = (e) => {
                previewImage.src = e.target.result;
                previewImage.classList.remove("d-none");
            };
            reader.readAsDataURL(file);
        } else if (type === "application/pdf") {
            previewPdf.src = URL.createObjectURL(file);
            previewPdf.classList.remove("d-none");
        } else if (type.startsWith("audio/")) {
            previewAudio.src = URL.createObjectURL(file);
            previewAudio.classList.remove("d-none");
        } else {
            fileInfo.innerHTML = `📁 Archivo: <strong>${file.name}</strong><br>Tipo: ${file.type || "desconocido"}`;
        }
    });
}


// ============================================================
// GUARDAR TRANSACCIÓN → POST /interpretar
// El frontend lee el texto del campo "glosa" y lo envía a la IA
// ============================================================

if (btnGuardar) {
    btnGuardar.addEventListener("click", async () => {
        const glosa = document.getElementById("glosa").value.trim();
        const fecha = document.getElementById("fecha").value;

        if (!glosa) {
            alert("Por favor ingresa una descripción (glosa) de la transacción.");
            return;
        }

        // Construir texto para enviar a la IA
        const textoIA = fecha
            ? `Fecha: ${fecha}. ${glosa}`
            : glosa;

        btnGuardar.disabled = true;
        btnGuardar.textContent = "Procesando con IA...";

        try {
            const resultado = await apiFetch("/interpretar", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ texto: textoIA, guardar: true })
            });

            const asientos = resultado.interpretacion?.asientos ?? [];
            asientosPendientes = asientos;

            renderPartidas(asientos);

            if (resultado.guardado) {
                const det = resultado.detalle_guardado;
                alert(`✔ Guardado correctamente.\nAsientos registrados: ${det.registrados}\nErrores: ${det.errores}`);
            }

        } catch (e) {
            alert("❌ Error al procesar: " + e.message);
        } finally {
            btnGuardar.disabled = false;
            btnGuardar.textContent = "Guardar Transacción";
        }
    });
}


// ============================================================
// RENDERIZAR PARTIDAS EN TABLA
// ============================================================

function renderPartidas(asientos) {
    tablaPartidas.innerHTML = "";
    let totalDebe = 0, totalHaber = 0;

    if (!asientos.length) {
        tablaPartidas.innerHTML = `<tr><td colspan="4" class="text-muted">No se detectaron partidas</td></tr>`;
        return;
    }

    asientos.forEach(asiento => {
        // Fila de cabecera del asiento
        const cabecera = document.createElement("tr");
        cabecera.className = "table-secondary";
        cabecera.innerHTML = `<td colspan="4"><strong>${asiento.fecha} — ${asiento.glosa}</strong></td>`;
        tablaPartidas.appendChild(cabecera);

        (asiento.partidas ?? []).forEach(p => {
            const debe  = p.tipo_movimiento === "D" ? p.monto : 0;
            const haber = p.tipo_movimiento === "H" ? p.monto : 0;
            totalDebe  += debe;
            totalHaber += haber;

            const fila = document.createElement("tr");
            fila.innerHTML = `
                <td>${p.codigo_cuenta}</td>
                <td>${p.nombre_cuenta ?? ""}</td>
                <td class="text-end">${debe > 0 ? debe.toFixed(2) : ""}</td>
                <td class="text-end">${haber > 0 ? haber.toFixed(2) : ""}</td>
            `;
            tablaPartidas.appendChild(fila);
        });
    });

    totalDebeEl.textContent  = totalDebe.toFixed(2);
    totalHaberEl.textContent = totalHaber.toFixed(2);
}


// ============================================================
// LIMPIAR
// ============================================================

document.querySelector(".btn-secondary")?.addEventListener("click", () => {
    document.getElementById("glosa").value = "";
    document.getElementById("fecha").value = "";
    tablaPartidas.innerHTML = `<tr><td colspan="4" class="text-muted">Las partidas se generarán automáticamente</td></tr>`;
    totalDebeEl.textContent  = "0.00";
    totalHaberEl.textContent = "0.00";
    if (inputArchivo) inputArchivo.value = "";
    previewImage.classList.add("d-none");
    previewPdf.classList.add("d-none");
    previewAudio.classList.add("d-none");
    fileInfo.textContent = "";
});

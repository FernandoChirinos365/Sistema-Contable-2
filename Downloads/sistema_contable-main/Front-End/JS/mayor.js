// ============================================================
// mayor.js — Libro Mayor (mayor.html)
// Conectado a GET /mayor y GET /mayor/{cod_cuenta}
// ============================================================

const tabla        = document.getElementById("tabla-mayor");
const btnFiltrar   = document.getElementById("btnFiltrar");
const filtroCuenta = document.getElementById("filtroCuenta");
const fechaDesde   = document.getElementById("fechaDesde");
const fechaHasta   = document.getElementById("fechaHasta");
const tituloCuenta = document.getElementById("tituloCuenta");


// ============================================================
// CARGAR CUENTAS DISPONIBLES EN EL SELECT
// ============================================================

async function cargarCuentasSelect() {
    try {
        const data = await apiFetch("/mayor");
        const cuentas = data.cuentas ?? [];

        // Limpiar opciones actuales (excepto la primera)
        filtroCuenta.innerHTML = `<option value="">Todas las cuentas</option>`;

        cuentas.forEach(c => {
            const opt = document.createElement("option");
            opt.value = c.cod_cuenta;
            opt.textContent = `${c.cod_cuenta} - ${c.nombre_cuenta}`;
            filtroCuenta.appendChild(opt);
        });

    } catch (e) {
        console.error("Error cargando cuentas:", e.message);
    }
}


// ============================================================
// RENDERIZAR TABLA
// ============================================================

function renderTabla(movimientos) {
    tabla.innerHTML = "";

    if (!movimientos.length) {
        tabla.innerHTML = `<tr><td colspan="5" class="text-muted text-center">Sin movimientos</td></tr>`;
        return;
    }

    movimientos.forEach(mov => {
        const fila = document.createElement("tr");
        fila.innerHTML = `
            <td>${mov.fecha}</td>
            <td>${mov.glosa}</td>
            <td class="text-end">${mov.debe > 0 ? mov.debe.toFixed(2) : ""}</td>
            <td class="text-end">${mov.haber > 0 ? mov.haber.toFixed(2) : ""}</td>
            <td class="text-end">${mov.saldo_acumulado?.toFixed(2) ?? ""}</td>
        `;
        tabla.appendChild(fila);
    });
}


// ============================================================
// FILTRAR
// ============================================================

btnFiltrar?.addEventListener("click", async () => {
    const codCuenta = filtroCuenta.value;
    const desde     = fechaDesde.value;
    const hasta     = fechaHasta.value;

    try {
        let movimientos = [];

        if (codCuenta) {
            // Filtrar por cuenta específica
            const data = await apiFetch(`/mayor/${codCuenta}`);
            movimientos = data.movimientos ?? [];
            tituloCuenta.textContent = `Código: ${filtroCuenta.options[filtroCuenta.selectedIndex].text}`;
        } else {
            // Traer todo el mayor agrupado y aplanar
            const data = await apiFetch("/mayor");
            const cuentas = data.cuentas ?? [];
            cuentas.forEach(c => movimientos.push(...(c.movimientos ?? [])));
            tituloCuenta.textContent = "Código: Todas las cuentas";
        }

        // Filtrar por fechas en el cliente
        if (desde) movimientos = movimientos.filter(m => m.fecha >= desde);
        if (hasta) movimientos = movimientos.filter(m => m.fecha <= hasta);

        renderTabla(movimientos);

    } catch (e) {
        alert("❌ Error al cargar el mayor: " + e.message);
    }
});


// ============================================================
// INICIO — cargar todo el mayor al abrir la página
// ============================================================

async function init() {
    await cargarCuentasSelect();

    try {
        const data = await apiFetch("/mayor");
        const cuentas = data.cuentas ?? [];
        const todos = [];
        cuentas.forEach(c => todos.push(...(c.movimientos ?? [])));
        renderTabla(todos);
        tituloCuenta.textContent = `Total cuentas: ${data.total_cuentas ?? 0}`;
    } catch (e) {
        tabla.innerHTML = `<tr><td colspan="5" class="text-danger">Error: ${e.message}</td></tr>`;
    }
}

document.addEventListener("DOMContentLoaded", init);

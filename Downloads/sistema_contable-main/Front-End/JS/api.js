// ============================================================
// api.js — URL base del backend
// Cambia esta URL si el servidor corre en otro puerto/host
// ============================================================

const API_BASE = "http://localhost:8000";

async function apiFetch(endpoint, options = {}) {
    try {
        const res = await fetch(API_BASE + endpoint, options);
        if (!res.ok) {
            const err = await res.json().catch(() => ({ detail: res.statusText }));
            throw new Error(err.detail || `Error ${res.status}`);
        }
        return await res.json();
    } catch (e) {
        console.error(`[API] ${endpoint}:`, e.message);
        throw e;
    }
}

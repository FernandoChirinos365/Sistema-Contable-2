import React, { useState } from "react";
import "./InputPanel.css";
import { useData } from "../../../context/DataContext";
import Button from "../../ui/Button/Button";
import { runRealOptimization } from "../../../services/optimizationService";

export default function InputPanel() {
  const { excelData, setOptimizationResults } = useData();
  const [horizonDays, setHorizonDays] = useState(7);
  const [minStockRatio, setMinStockRatio] = useState(0.20);
  const [costA, setCostA] = useState(0.001);
  const [costB, setCostB] = useState(0.0015);
  const [isLoading, setIsLoading] = useState(false);

  const handleRunOptimization = async () => {
    if (!excelData || excelData.length === 0) {
      alert('❌ Por favor, carga un dataset primero');
      return;
    }

    setIsLoading(true);

    try {
      // USAR OPTIMIZACIÓN REAL CON LINGO
      const realResults = await runRealOptimization(excelData);
      
      // Guardar resultados reales en el contexto
      setOptimizationResults(realResults);
      
      // Mostrar éxito
      alert(`✅ Optimización completada exitosamente!\n\n• ${realResults.recordsProcessed.toLocaleString()} registros procesados\n• Costo total: S/ ${realResults.totalCost.toLocaleString()}\n• Reducción: ${realResults.costReduction}%`);
      
    } catch (error) {
      console.error('Error en optimización LINGO:', error);
      alert(`❌ Error en optimización: ${error.message || 'Error al conectar con el motor de optimización'}`);
    } finally {
      setIsLoading(false);
    }
  };

  const handleRunMockOptimization = async () => {
    if (!excelData || excelData.length === 0) {
      alert('❌ Por favor, carga un dataset primero');
      return;
    }

    setIsLoading(true);

    try {
      // Simular proceso de optimización (2 segundos)
      await new Promise(resolve => setTimeout(resolve, 2000));

      // Generar resultados simulados basados en tus datos reales
      const mockResults = {
        recordsProcessed: excelData.length,
        totalCost: 15420.50,
        costReduction: 12.5,
        serviceLevel: 98.2,
        weeklyPlan: [
          { day: 'Lunes', typeA: 3, typeB: 2, amount: 450000 },
          { day: 'Martes', typeA: 2, typeB: 1, amount: 280000 },
          { day: 'Miércoles', typeA: 4, typeB: 3, amount: 620000 },
          { day: 'Jueves', typeA: 3, typeB: 2, amount: 410000 },
          { day: 'Viernes', typeA: 5, typeB: 4, amount: 780000 },
          { day: 'Sábado', typeA: 2, typeB: 1, amount: 220000 },
          { day: 'Domingo', typeA: 1, typeB: 1, amount: 150000 }
        ],
        recommendations: [
          'Aumentar reposición los viernes en un 15%',
          'Reducir inventario en cajeros Tipo B los domingos',
          'Optimizar rutas de recarga para ahorrar costos de transporte'
        ],
        parameters: {
          horizon: horizonDays,
          securityLevel: minStockRatio,
          costTypeA: costA,
          costTypeB: costB
        },
        // Campos adicionales para compatibilidad con LINGO
        detailedPlan: excelData.slice(0, 50).map((row, index) => ({
          FECHA: row.FECHA || row.fecha_transaccion || `2023060${(index % 9) + 1}`,
          CODIGO: row.CODIGO || row.codigo_cajero || `C${(index % 50) + 1}`,
          TIPO: row.TIPO || (row.tipo_cajero === 'A' ? 1 : 2),
          SALDO_INICIAL: row.SALDO_INICIAL || row.saldo_inicial || Math.round(Math.random() * 1000000),
          DEMANDA: row.DEMANDA || row.demanda || Math.round(Math.random() * 300000),
          ABASTECIMIENTO: Math.round(Math.random() * 500000),
          SALDO_FINAL: Math.round(Math.random() * 800000),
          DISPONIBILIDAD: Math.random() > 0.3
        })),
        optimizationDate: new Date().toISOString()
      };

      // Guardar resultados en el contexto
      setOptimizationResults(mockResults);
      
    } catch (error) {
      console.error('Error en optimización simulada:', error);
      alert('❌ Error al ejecutar la optimización simulada');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="input-panel card">
      <h3>⚙️ Configuración de Optimización</h3>
      
      <div className="input-group">
        <label>📊 Registros cargados:</label>
        <div className="value-display">
          <strong>{excelData?.length.toLocaleString() ?? '0'}</strong>
          {excelData && (
            <span className="data-info">
              {excelData.length > 0 && ` (Último: ${excelData[0].FECHA || excelData[0].fecha_transaccion})`}
            </span>
          )}
        </div>
      </div>

      <div className="parameters-section">
        <h4>📈 Parámetros del Modelo</h4>
        
        <div className="input-group">
          <label>Horizonte de planificación (días)</label>
          <input
            type="number"
            min="1"
            max="30"
            value={horizonDays}
            onChange={(e) => setHorizonDays(Number(e.target.value))}
            disabled={isLoading}
          />
          <span className="input-help">Período para la optimización</span>
        </div>

        <div className="input-group">
          <label>Nivel de seguridad (stock mínimo)</label>
          <input
            type="number"
            step="0.05"
            min="0.1"
            max="0.5"
            value={minStockRatio}
            onChange={(e) => setMinStockRatio(parseFloat(e.target.value))}
            disabled={isLoading}
          />
          <span className="input-help">20% = stock mínimo del 20% de capacidad</span>
        </div>

        <div className="costs-section">
          <h5>💰 Costos de Reposición</h5>
          <div className="costs-row">
            <div className="input-group small">
              <label>Costo Tipo A</label>
              <input
                type="number"
                step="0.0001"
                min="0.0001"
                max="0.01"
                value={costA}
                onChange={(e) => setCostA(parseFloat(e.target.value))}
                disabled={isLoading}
              />
              <span className="cost-percentage">({(costA * 100).toFixed(2)}%)</span>
            </div>

            <div className="input-group small">
              <label>Costo Tipo B</label>
              <input
                type="number"
                step="0.0001"
                min="0.0001"
                max="0.01"
                value={costB}
                onChange={(e) => setCostB(parseFloat(e.target.value))}
                disabled={isLoading}
              />
              <span className="cost-percentage">({(costB * 100).toFixed(2)}%)</span>
            </div>
          </div>
        </div>
      </div>

      <div className="optimization-actions">
        <div className="action-buttons">
          <Button
            onClick={handleRunOptimization}
            variant="primary"
            disabled={isLoading || !excelData}
            className="optimize-btn"
          >
            {isLoading ? (
              <>
                <span className="loading-spinner-small"></span>
                Ejecutando LINGO...
              </>
            ) : (
              '🚀 Optimización LINGO'
            )}
          </Button>

          <Button
            onClick={handleRunMockOptimization}
            variant="outline"
            disabled={isLoading || !excelData}
            className="mock-optimize-btn"
          >
            {isLoading ? (
              <>
                <span className="loading-spinner-small"></span>
                Simulando...
              </>
            ) : (
              '🔧 Simulación Rápida'
            )}
          </Button>
        </div>

        {!excelData && (
          <span className="warning-text">
            ⚠️ Debes cargar un dataset primero desde el panel de carga
          </span>
        )}

        {excelData && (
          <div className="optimization-info">
            <p><strong>Motor LINGO:</strong> Modelo matemático para optimización de reposición</p>
            <p><strong>Salida esperada:</strong> Plan detallado por cajero y día + Resumen semanal</p>
          </div>
        )}
      </div>

      {/* Información del estado actual */}
      {isLoading && (
        <div className="loading-overlay">
          <div className="loading-content">
            <span className="loading-spinner"></span>
            <p>Procesando {excelData?.length.toLocaleString()} registros con LINGO...</p>
            <p className="loading-subtitle">Esto puede tomar algunos segundos</p>
          </div>
        </div>
      )}
    </div>
  );
}
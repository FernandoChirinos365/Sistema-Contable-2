// src/services/optimizationService.js
// Servicio para optimización de rutas y costos conectado con LINGO

// Función para transformar datos de LINGO a formato React
export const transformLingoToReact = (lingoResults) => {
  // Agrupar por día de la semana
  const weeklyPlan = {};
  
  lingoResults.forEach(row => {
    // CORRECCIÓN: Manejo correcto de fechas YYYYMMDD
    const fechaStr = row.FECHA.toString();
    const fecha = new Date(
      parseInt(fechaStr.substring(0, 4)),
      parseInt(fechaStr.substring(4, 6)) - 1,
      parseInt(fechaStr.substring(6, 8))
    );
    const diaSemana = fecha.getDay(); // 0=Domingo, 1=Lunes, etc.
    const diaNombre = ['Domingo', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado'][diaSemana];
    const tipoCajero = row.TIPO === 1 ? 'A' : 'B';
    
    if (!weeklyPlan[diaNombre]) {
      weeklyPlan[diaNombre] = { typeA: 0, typeB: 0, totalAmount: 0 };
    }
    
    if (tipoCajero === 'A') {
      weeklyPlan[diaNombre].typeA++;
    } else {
      weeklyPlan[diaNombre].typeB++;
    }
    
    weeklyPlan[diaNombre].totalAmount += row.ABASTECIMIENTO || 0;
  });
  
  // Convertir a array para React
  return Object.entries(weeklyPlan).map(([day, data]) => ({
    day,
    typeA: data.typeA,
    typeB: data.typeB,
    amount: data.totalAmount
  }));
};

// Funciones auxiliares para cálculos
const calculateTotalCost = (lingoResults) => {
  return lingoResults.reduce((total, row) => {
    const costo = row.TIPO === 1 ? 0.001 : 0.0015;
    return total + (row.ABASTECIMIENTO || 0) * costo;
  }, 0);
};

const calculateServiceLevel = (lingoResults) => {
  const totalTransactions = lingoResults.length;
  const successfulTransactions = lingoResults.filter(row => 
    (row.SALDO_FINAL || 0) >= ((row.SALDO_INICIAL || 0) * 0.2)
  ).length;
  return totalTransactions > 0 ? (successfulTransactions / totalTransactions * 100).toFixed(1) : 0;
};

const generateRecommendations = (lingoResults) => {
  const recommendations = [];
  
  // Analizar patrones de reposición
  const totalReposicion = lingoResults.reduce((sum, row) => sum + (row.ABASTECIMIENTO || 0), 0);
  const avgReposicion = totalReposicion / lingoResults.length;
  
  // Recomendación basada en promedio de reposición
  if (avgReposicion > 500000) {
    recommendations.push('Considerar aumentar frecuencia de reposición para reducir montos individuales');
  } else {
    recommendations.push('Optimizar rutas para consolidar reposiciones y reducir costos de transporte');
  }
  
  // Analizar disponibilidad
  const totalDisponible = lingoResults.filter(row => row.DISPONIBILIDAD).length;
  const tasaDisponibilidad = (totalDisponible / lingoResults.length) * 100;
  
  if (tasaDisponibilidad < 80) {
    recommendations.push('Mejorar programación de mantenimiento para aumentar disponibilidad');
  }
  
  // Recomendaciones generales
  recommendations.push('Balancear inventario entre cajeros Tipo A y B según demanda');
  recommendations.push('Revisar niveles de seguridad stock basado en patrones de demanda histórica');
  
  return recommendations;
};

const calculateCostReduction = (lingoResults, excelData) => {
  // Calcular reducción de costos vs escenario base
  const currentCost = excelData.reduce((sum, row) => {
    const costo = row.tipo_cajero === 'A' ? 0.001 : 0.0015;
    return sum + (row.abastecimiento || row.demanda * 0.8) * costo;
  }, 0);
  
  const optimizedCost = calculateTotalCost(lingoResults);
  
  if (currentCost > 0) {
    return ((currentCost - optimizedCost) / currentCost * 100).toFixed(1);
  }
  return 0;
};

// Función principal de optimización real
export const runRealOptimization = async (excelData) => {
  try {
    console.log('🔄 Iniciando optimización LINGO...');
    console.log('📥 Datos recibidos en servicio (primer registro):', excelData[0]);
    
    // 1. Transformar datos de React a formato LINGO
    const lingoData = transformToLingoFormat(excelData);
    console.log('🔄 Datos transformados para LINGO (primer registro):', lingoData[0]);
    
    // 2. Ejecutar LINGO (aquí necesitas conectar con tu backend)
    const lingoResults = await executeLingo(lingoData);
    console.log('📤 Resultados de LINGO (primer registro):', lingoResults[0]);
    
    // 3. Transformar resultados de LINGO
    const finalResults = {
      detailedPlan: lingoResults,
      weeklyPlan: transformLingoToReact(lingoResults),
      totalCost: calculateTotalCost(lingoResults),
      costReduction: calculateCostReduction(lingoResults, excelData),
      serviceLevel: calculateServiceLevel(lingoResults),
      recordsProcessed: excelData.length,
      recommendations: generateRecommendations(lingoResults),
      optimizationDate: new Date().toISOString()
    };

    console.log('🎯 Resultados finales generados:', finalResults);
    return finalResults;
    
  } catch (error) {
    console.error('❌ Error en optimización real:', error);
    throw error;
  }
};

// Función temporal para simular LINGO (eliminar cuando tengas el real)
const executeLingo = async (lingoData) => {
  console.log('🔧 Ejecutando simulación LINGO...');
  // Por ahora, simular los resultados basados en tus datos
  // Reemplazar esto con la conexión real a LINGO
  return simulateLingoResults(lingoData);
};

const simulateLingoResults = (lingoData) => {
  console.log('🎲 Generando resultados simulados...');
  // Simular resultados similares a tu output real de LINGO
  return lingoData.map((item, index) => {
    const demanda = item.demanda || 0;
    const saldoInicial = item.saldo_inicial || 0;
    const capacidadMax = item.tipo === 1 ? 1000000 : 1300000;
    const capacidadMin = capacidadMax * 0.2;
    
    // Lógica de reposición basada en tu modelo LINGO - MEJORADA
    let abastecimiento = 0;
    
    // Si el saldo después de satisfacer demanda es menor al mínimo, reponer
    if ((saldoInicial - demanda) < capacidadMin) {
      abastecimiento = Math.min(capacidadMax - saldoInicial, capacidadMax * 0.8);
    }
    
    // Asegurar que el abastecimiento sea múltiplo de 10,000 para realismo
    abastecimiento = Math.round(abastecimiento / 10000) * 10000;
    
    const saldoFinal = saldoInicial + abastecimiento - demanda;
    
    // Lógica de disponibilidad mejorada (basada en día de la semana)
    const fechaStr = item.fecha.toString();
    const dia = parseInt(fechaStr.substring(6, 8));
    const disponibilidad = (dia % 7) !== 0; // No disponible los domingos
    
    return {
      FECHA: item.fecha,
      CODIGO: item.cajero,
      TIPO: item.tipo,
      SALDO_INICIAL: saldoInicial,
      DEMANDA: demanda,
      ABASTECIMIENTO: abastecimiento,
      SALDO_FINAL: Math.round(saldoFinal),
      DISPONIBILIDAD: disponibilidad
    };
  });
};

// CORRECCIÓN COMPLETA: Función transformToLingoFormat MEJORADA
const transformToLingoFormat = (excelData) => {
  console.log('🔄 Transformando datos Excel a formato LINGO...');
  
  return excelData.map((row, index) => {
    // MAPEO CORRECTO PARA TU ESTRUCTURA DE DATOS
    const fecha = row.fecha_transaccion || row.FECHA || row.fecha;
    const cajero = row.codigo_cajero || row.CODIGO || row.cajero;
    
    // CONVERSIÓN CORRECTA DE "A"/"B" a 1/2
    let tipo;
    if (row.TIPO) {
      tipo = row.TIPO;
    } else if (row.tipo_cajero) {
      tipo = row.tipo_cajero === 'A' ? 1 : 2;
    } else {
      tipo = 2; // Default a Tipo B
    }
    
    const saldo_inicial = row.saldo_inicial || row.SALDO_INICIAL || 0;
    const demanda = row.demanda || row.DEMANDA || 0;

    if (index < 3) { // Log solo primeros 3 registros para debug
      console.log(`📝 Registro ${index}:`, { 
        fecha, 
        cajero, 
        tipo_cajero: row.tipo_cajero, 
        tipo, 
        saldo_inicial, 
        demanda 
      });
    }

    return {
      fecha,
      cajero,
      tipo,
      saldo_inicial,
      demanda
    };
  });
};

// Servicio principal (mantener compatibilidad con tu código existente)
export const optimizationService = {
  
  // Ejecutar optimización principal (ahora usa LINGO)
  async runOptimization(data, parameters) {
    const { costA, costB, securityLevel, capacity, allowedDays } = parameters;
    
    // Validar parámetros primero
    const validation = this.validateOptimizationParameters(parameters);
    if (!validation.isValid) {
      throw new Error(validation.errors.join(', '));
    }
    
    // Usar la optimización real con LINGO
    const realResults = await runRealOptimization(data);
    
    // Mantener compatibilidad con estructura esperada
    return {
      ...realResults,
      parameters,
      timestamp: new Date().toISOString(),
      // Campos adicionales para compatibilidad
      comparison: this.compareWithCurrentMethod(realResults, data),
      totalATMs: new Set(data.map(item => item.cajero || item.CODIGO)).size
    };
  },

  // Preparar datos para optimización (mantener para compatibilidad)
  prepareOptimizationData(data, parameters) {
    return data; // Ya no necesitamos agrupar, LINGO maneja los datos directamente
  },

  // Calcular plan óptimo (ahora delegado a LINGO)
  calculateOptimalPlan(data, parameters) {
    // Esta función ya no se usa directamente, se delega a runRealOptimization
    return {
      weeklyPlan: [],
      totalCost: 0,
      avgServiceLevel: 0,
      totalATMs: 0,
      optimizationDate: new Date().toISOString()
    };
  },

  // Calcular demanda promedio por cajero (para compatibilidad)
  calculateATMAverageDemand(atm) {
    if (atm.dailyData) {
      const demands = Object.values(atm.dailyData).map(day => day.demand);
      return demands.reduce((sum, demand) => sum + demand, 0) / demands.length;
    }
    return atm.demanda || 0;
  },

  // Calcular nivel de servicio (para compatibilidad)
  calculateServiceLevel(supply, demand) {
    if (supply >= demand) return 1.0;
    return supply / demand;
  },

  // Comparar con método actual
  compareWithCurrentMethod(optimized, historicalData) {
    const currentCost = this.estimateCurrentCost(historicalData);
    const savings = ((currentCost - optimized.totalCost) / currentCost) * 100;
    
    return {
      currentCost: Math.round(currentCost * 100) / 100,
      optimizedCost: optimized.totalCost,
      savings: Math.round(savings * 100) / 100,
      improvement: Math.round((optimized.serviceLevel - 85) * 100) / 100 // vs 85% base
    };
  },

  // Estimar costo actual basado en datos históricos
  estimateCurrentCost(data) {
    // Simular cálculo de costo actual más realista
    const baseCost = data.length * 200; // Costo base por cajero
    const variableCost = data.reduce((sum, item) => {
      const costo = item.tipo_cajero === 'A' ? 0.001 : 0.0015;
      return sum + (item.demanda || item.monto || 0) * costo;
    }, 0);
    
    return baseCost + variableCost;
  },

  // Validar parámetros de optimización
  validateOptimizationParameters(parameters) {
    const { costA, costB, securityLevel, capacity } = parameters;
    const errors = [];
    
    if (costA < 0.001 || costA > 0.002) {
      errors.push('Costo Tipo A debe estar entre 0.001 y 0.002');
    }
    
    if (costB < 0.0015 || costB > 0.003) {
      errors.push('Costo Tipo B debe estar entre 0.0015 y 0.003');
    }
    
    if (securityLevel < 10 || securityLevel > 40) {
      errors.push('Nivel de seguridad debe estar entre 10% y 40%');
    }
    
    if (capacity !== 'auto' && (capacity < 100000 || capacity > 2000000)) {
      errors.push('Capacidad debe ser "auto" o estar entre 100,000 y 2,000,000');
    }
    
    return {
      isValid: errors.length === 0,
      errors
    };
  }
};

// Exportar todas las funciones necesarias
export default optimizationService;
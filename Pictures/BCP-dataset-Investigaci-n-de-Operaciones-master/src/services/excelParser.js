import * as XLSX from 'xlsx';

export const readExcelFile = (file) => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();

    reader.onload = (e) => {
      try {
        const data = new Uint8Array(e.target.result);
        const workbook = XLSX.read(data, { type: 'array' });
        
        // Tomar la primera hoja
        const firstSheetName = workbook.SheetNames[0];
        const worksheet = workbook.Sheets[firstSheetName];
        
        // ✅ CORRECCIÓN: Usar sheet_to_json con header: 1 para obtener arrays
        const jsonData = XLSX.utils.sheet_to_json(worksheet, { header: 1 });
        
        console.log('📊 Datos crudos del Excel:', jsonData.slice(0, 3));
        
        // Separar headers y datos
        const headers = jsonData[0] || [];
        const rows = jsonData.slice(1);
        
        console.log('🔍 Headers detectados:', headers);
        
        // ✅ CORRECCIÓN CRÍTICA: Normalizar nombres de headers
        const normalizedHeaders = headers.map(header => {
          if (!header) return 'unknown';
          
          // Limpiar y normalizar nombres de columnas
          const cleanHeader = header.toString()
            .toLowerCase()
            .replace(/\s+/g, '_')
            .replace(/\|/g, '')
            .replace(/[^\w_]/g, '')
            .trim();
            
          // Mapeo explícito de nombres conocidos
          if (cleanHeader.includes('fecha')) return 'fecha_transaccion';
          if (cleanHeader.includes('codigo') || cleanHeader.includes('cajero')) return 'codigo_cajero';
          if (cleanHeader.includes('tipo_cajero')) return 'tipo_cajero';
          if (cleanHeader.includes('saldo_inicial')) return 'saldo_inicial';
          if (cleanHeader.includes('demanda')) return 'demanda';
          if (cleanHeader.includes('abastecimient') || cleanHeader.includes('abastecimiento')) return 'abastecimiento';
          if (cleanHeader.includes('saldo_final')) return 'saldo_final';
          
          return cleanHeader;
        });
        
        console.log('🔄 Headers normalizados:', normalizedHeaders);
        
        // Convertir a array de objetos con nombres normalizados
        const dataObjects = rows.map((row, index) => {
          const obj = {};
          normalizedHeaders.forEach((header, colIndex) => {
            // Manejar valores undefined o null
            obj[header] = row[colIndex] !== undefined ? row[colIndex] : null;
          });
          
          // ✅ LOG para debug (solo primeros 3 registros)
          if (index < 3) {
            console.log(`📝 Registro ${index} normalizado:`, obj);
          }
          
          return obj;
        });

        console.log('✅ Datos procesados. Primer registro:', dataObjects[0]);
        
        resolve({
          headers: normalizedHeaders, // Devolver headers normalizados
          data: dataObjects,
          rawData: jsonData
        });
      } catch (error) {
        console.error('❌ Error en excelParser:', error);
        reject(new Error('Error al procesar el archivo Excel: ' + error.message));
      }
    };

    reader.onerror = () => {
      reject(new Error('Error al leer el archivo'));
    };

    reader.readAsArrayBuffer(file);
  });
};

export const exportToExcel = (data, filename = 'datos.xlsx') => {
  const worksheet = XLSX.utils.json_to_sheet(data);
  const workbook = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(workbook, worksheet, 'Datos');
  XLSX.writeFile(workbook, filename);
};
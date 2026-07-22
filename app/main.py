from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Simulador de Liquidación Integral",
    description="Simulador tributario integral de IGV, renta, detracciones, percepciones, retenciones, multas, PDT 0621 auxiliar y Excel consolidado.",
    version="3.1.0"
)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Simulador de Liquidación Integral</title>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/exceljs@4.4.0/dist/exceljs.min.js"></script>

    <style>
        :root {
            --azul: #1F4E79;
            --azul-oscuro: #173B5C;
            --azul-suave: #EAF3F8;
            --verde-suave: #EAF7F0;
            --lila-suave: #F3EFFB;
            --crema: #FFF8EC;
            --rojo-suave: #FDEDEC;
            --gris: #253746;
            --gris-suave: #F4F8FB;
            --borde: #D9E2EC;
            --blanco: #FFFFFF;
            --naranja: #E67E22;
            --verde: #287D5A;
            --rojo: #C0392B;
        }

        body {
            font-family: "Segoe UI", Arial, sans-serif;
            background: var(--gris-suave);
            margin: 0;
            color: var(--gris);
        }

        header {
            background: linear-gradient(135deg, #1F4E79, #2D6A9F);
            color: white;
            padding: 36px 56px;
            box-shadow: 0 4px 16px rgba(31, 78, 121, 0.20);
        }

        header h1 {
            margin: 0;
            font-size: 34px;
            line-height: 1.25;
        }

        header p {
            margin-top: 12px;
            font-size: 16px;
        }

        .contenedor {
            max-width: 1280px;
            margin: 34px auto;
            padding: 20px;
        }

        .tarjeta {
            background: white;
            border-radius: 18px;
            padding: 28px;
            margin-bottom: 28px;
            border: 1px solid var(--borde);
            box-shadow: 0 8px 22px rgba(31, 78, 121, 0.10);
        }

        h2 {
            color: var(--azul-oscuro);
            margin-top: 0;
        }

        h3 {
            color: var(--azul);
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 18px;
        }

        .bloque {
            border: 1px solid var(--borde);
            border-radius: 16px;
            padding: 18px;
            background: #F8FBFD;
            margin-bottom: 18px;
        }

        .verde-suave { background: var(--verde-suave); }
        .lila-suave { background: var(--lila-suave); }
        .crema { background: var(--crema); }
        .rojo-suave { background: var(--rojo-suave); }

        label {
            display: block;
            font-weight: 600;
            margin-top: 12px;
            margin-bottom: 6px;
        }

        input, select {
            width: 100%;
            padding: 11px;
            border-radius: 10px;
            border: 1px solid var(--borde);
            box-sizing: border-box;
            font-size: 14px;
        }

        button {
            background: var(--azul);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 13px 18px;
            font-weight: 700;
            cursor: pointer;
            margin-top: 18px;
            margin-right: 8px;
        }

        button:hover { background: var(--azul-oscuro); }

        .boton-verde { background: var(--verde); }
        .boton-naranja { background: var(--naranja); }
        .boton-rojo { background: var(--rojo); }

        .resultado {
            background: var(--azul-suave);
            border: 1px solid var(--borde);
            border-radius: 14px;
            padding: 18px;
            white-space: pre-wrap;
            font-family: Consolas, monospace;
            font-size: 14px;
            margin-top: 16px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 18px;
            font-size: 14px;
        }

        th {
            background: var(--azul);
            color: white;
            padding: 10px;
            text-align: left;
        }

        td {
            border: 1px solid var(--borde);
            padding: 9px;
        }

        .positivo {
            color: var(--rojo);
            font-weight: 700;
        }

        .negativo {
            color: var(--verde);
            font-weight: 700;
        }

        .subtitulo {
            font-weight: 700;
            background: #F8FBFD;
        }

        .alerta {
            background: var(--rojo-suave);
            border-left: 5px solid var(--rojo);
            padding: 14px;
            border-radius: 12px;
            margin-bottom: 10px;
        }

        .ok {
            background: var(--verde-suave);
            border-left: 5px solid var(--verde);
            padding: 14px;
            border-radius: 12px;
            margin-bottom: 10px;
        }

        .nota {
            background: #FFF8EC;
            border: 1px solid #F5D7A1;
            padding: 14px;
            border-radius: 12px;
            color: #5D4E2A;
            margin-top: 15px;
            line-height: 1.55;
        }

        .mini {
            font-size: 13px;
            line-height: 1.5;
        }

        .institucional {
            background: linear-gradient(135deg, #F8FBFD, #F3EFFB);
            border-left: 6px solid var(--azul);
        }

        .lista-integrantes {
            list-style: none;
            padding-left: 0;
        }

        .lista-integrantes li {
            background: white;
            border: 1px solid var(--borde);
            border-radius: 10px;
            padding: 10px 14px;
            margin-bottom: 8px;
            font-weight: 500;
        }

        footer {
            text-align: center;
            padding: 24px;
            color: #5D6D7E;
            font-size: 13px;
        }

        @media print {
            button { display: none; }
            body { background: white; }
            .tarjeta {
                box-shadow: none;
                border: 1px solid #ccc;
            }
        }

        @media (max-width: 650px) {
            header { padding: 28px 24px; }
            header h1 { font-size: 27px; }
            .contenedor { padding: 12px; }
            button {
                width: 100%;
                margin-right: 0;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>Simulador de Liquidación Integral y Mapa de Contingencias</h1>
    <p>Capítulo XII | IGV, Renta, SPOT, percepciones, retenciones, multas, intereses, PDT 0621 auxiliar y Excel consolidado.</p>
</header>

<div class="contenedor">

    <div class="tarjeta">
        <h2>Datos brutos del periodo tributario</h2>
        <p>
            Ingrese los importes del periodo. Puede indicar si los montos de ventas y compras están
            <b>con IGV incluido</b> o <b>sin IGV</b>. El sistema calculará automáticamente la base imponible,
            el IGV, la renta, multas, contingencias, Excel consolidado con fórmulas y PDF auxiliar PDT 0621.
        </p>

        <div class="bloque crema">
            <h3>Datos del contribuyente para reporte auxiliar PDT 0621</h3>

            <div class="grid">
                <div>
                    <label>RUC</label>
                    <input id="ruc_contribuyente" value="20481114323">
                </div>

                <div>
                    <label>Razón social</label>
                    <input id="razon_social_contribuyente" value="COMERCIALIZADORA SAN GABRIEL SRL">
                </div>

                <div>
                    <label>Número de orden</label>
                    <input id="numero_orden" value="0000000001">
                </div>

                <div>
                    <label>Tipo de declaración</label>
                    <select id="tipo_declaracion">
                        <option value="Original">Original</option>
                        <option value="Sustitutoria">Sustitutoria</option>
                        <option value="Rectificatoria">Rectificatoria</option>
                    </select>
                </div>

                <div>
                    <label>Fecha de presentación</label>
                    <input id="fecha_presentacion" type="date">
                </div>

                <div>
                    <label>Tipo de moneda</label>
                    <select id="tipo_moneda">
                        <option value="Soles">Soles</option>
                        <option value="Dólares">Dólares</option>
                    </select>
                </div>
            </div>
        </div>

        <div class="grid">

            <div class="bloque verde-suave">
                <h3>1. Ventas y compras</h3>

                <label>Periodo tributario</label>
                <input id="periodo" value="ABRIL 2026">

                <label>Ventas gravadas - importe ingresado</label>
                <input id="ventas_gravadas" type="number" value="145000">

                <label>¿El importe de ventas gravadas está con IGV?</label>
                <select id="ventas_incluye_igv">
                    <option value="no" selected>No, está sin IGV / base imponible</option>
                    <option value="si">Sí, está con IGV incluido</option>
                </select>

                <label>Ventas no gravadas</label>
                <input id="ventas_no_gravadas" type="number" value="0">

                <label>Compras gravadas - importe ingresado</label>
                <input id="compras_gravadas" type="number" value="95000">

                <label>¿El importe de compras gravadas está con IGV?</label>
                <select id="compras_incluye_igv">
                    <option value="no" selected>No, está sin IGV / base imponible</option>
                    <option value="si">Sí, está con IGV incluido</option>
                </select>

                <label>Tasa IGV total (%)</label>
                <input id="tasa_igv" type="number" step="0.01" value="18">

                <div class="nota mini">
                    <b>Uso educativo:</b><br>
                    Si seleccionas “sin IGV”, el sistema calcula: IGV = base × tasa.<br>
                    Si seleccionas “con IGV incluido”, el sistema calcula: base = total / (1 + tasa) e IGV = total - base.
                </div>
            </div>

            <div class="bloque lila-suave">
                <h3>2. Saldos, retenciones, percepciones y detracciones</h3>

                <label>Saldo a favor del IGV del periodo anterior</label>
                <input id="saldo_favor_igv_anterior" type="number" value="1850">

                <label>Percepciones declaradas en el periodo</label>
                <input id="percepciones_periodo" type="number" value="1150">

                <label>Saldo de percepciones de periodos anteriores</label>
                <input id="percepciones_anteriores" type="number" value="600">

                <label>Retenciones declaradas en el periodo</label>
                <input id="retenciones_periodo" type="number" value="980">

                <label>Saldo de retenciones de periodos anteriores</label>
                <input id="retenciones_anteriores" type="number" value="850">

                <label>Detracciones aplicadas como pago</label>
                <input id="detracciones_aplicadas" type="number" value="0">
            </div>

            <div class="bloque crema">
                <h3>3. Renta, ITAN y otros pagos</h3>

                <label>Régimen tributario</label>
                <select id="regimen" onchange="actualizarRentaPorRegimen()">
                    <option value="manual">Manual</option>
                    <option value="general">Régimen General</option>
                    <option value="mype" selected>Régimen MYPE Tributario</option>
                    <option value="especial">Régimen Especial de Renta</option>
                    <option value="rus">Nuevo RUS / No aplica renta empresarial</option>
                </select>

                <label>Base renta automática</label>
                <input id="base_renta_auto" type="number" value="145000" readonly>

                <label>Ajuste a la base de renta</label>
                <input id="ajuste_base_renta" type="number" value="0">

                <label>Tasa de renta mensual (%)</label>
                <input id="tasa_renta" type="number" step="0.01" value="1">

                <label>Coeficiente de renta, si aplica (%)</label>
                <input id="coeficiente_renta" type="number" step="0.01" value="1.5">

                <label>Saldo a favor de renta anterior / DDJJ anual</label>
                <input id="saldo_favor_renta_anterior" type="number" value="1500">

                <label>ITAN aplicado contra renta</label>
                <input id="itan_aplicado" type="number" value="2500">

                <label>Pagos previos de renta</label>
                <input id="pagos_previos_renta" type="number" value="0">

                <label>Interés moratorio u otros cargos</label>
                <input id="interes_moratorio" type="number" value="0">
            </div>

        </div>

        <button class="boton-verde" onclick="calcular()">Calcular liquidación</button>
        <button onclick="agregarMesAlConsolidado()">Agregar mes al consolidado</button>
        <button onclick="descargarExcelProfesional()">Descargar Excel profesional</button>
        <button onclick="generarPDT0621PDF()">Generar PDF PDT 0621</button>
        <button class="boton-naranja" onclick="window.print()">Imprimir / guardar PDF</button>
        <button class="boton-rojo" onclick="limpiar()">Limpiar</button>

        <div id="resultado" class="resultado">
            Presione “Calcular liquidación” para generar el resumen.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Cuadros auxiliares educativos: detracciones, percepciones y retenciones</h2>

        <p>
            Estos cuadros permiten simular operaciones sujetas a sistemas administrativos del IGV.
            Las tasas son editables porque dependen del tipo de operación, actividad económica,
            régimen aplicable y condición del contribuyente.
        </p>

        <div class="grid">
            <div class="bloque verde-suave">
                <h3>Detracción / SPOT</h3>

                <div class="nota mini">
                    <b>¿Quién detrae?</b><br>
                    Generalmente detrae el comprador o usuario del servicio afecto al SPOT.
                    El importe detraído no se entrega directamente al proveedor, sino que se deposita
                    en su cuenta del Banco de la Nación.
                    <br><br>
                    <b>¿Quién recibe el depósito?</b><br>
                    El proveedor o prestador del servicio.
                    <br><br>
                    <b>¿Para qué sirve?</b><br>
                    El proveedor puede usar esos fondos para pagar tributos, multas, pagos a cuenta
                    e intereses administrados por SUNAT.
                </div>

                <label>Tipo de operación o servicio</label>
                <select id="tipo_spot">
                    <option value="general">Operación sujeta a SPOT - General</option>
                    <option value="transporte" selected>Servicio de transporte de bienes</option>
                    <option value="confeccion">Servicio de confección / fabricación por encargo</option>
                    <option value="otros_servicios">Otros servicios empresariales</option>
                    <option value="no_sujeto">No sujeto a SPOT</option>
                </select>

                <label>Valor venta / importe de la operación</label>
                <input id="spot_valor_venta" type="number" value="20000">

                <label>¿El importe SPOT está con IGV?</label>
                <select id="spot_incluye_igv">
                    <option value="no" selected>No, está sin IGV / valor venta</option>
                    <option value="si">Sí, está con IGV incluido</option>
                </select>

                <label>Tasa IGV (%)</label>
                <input id="spot_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa detracción (%)</label>
                <input id="spot_tasa" type="number" step="0.01" value="4">

                <label>Cuenta Banco de la Nación</label>
                <input id="spot_cuenta" value="CTA. CTE. BANCO DE LA NACIÓN">

                <label>Situación del depósito</label>
                <select id="spot_situacion">
                    <option value="En fecha">Depósito efectuado en fecha</option>
                    <option value="Fuera de plazo" selected>Depósito fuera de plazo</option>
                    <option value="Pendiente">Depósito pendiente</option>
                    <option value="No aplica">No aplica</option>
                </select>
            </div>

            <div class="bloque lila-suave">
                <h3>Percepción</h3>

                <div class="nota mini">
                    <b>¿Quién percibe?</b><br>
                    El agente de percepción, normalmente el vendedor designado o SUNAT en importaciones.
                    <br><br>
                    <b>¿Quién paga la percepción?</b><br>
                    El cliente o importador paga un importe adicional al precio.
                    <br><br>
                    <b>¿Para qué sirve?</b><br>
                    El cliente puede usar la percepción como crédito contra el IGV mensual.
                </div>

                <label>Comprobante</label>
                <input id="percepcion_comprobante" value="F001-15">

                <label>Valor venta / importe de la operación</label>
                <input id="percepcion_valor_venta" type="number" value="2724.58">

                <label>¿El importe de percepción está con IGV?</label>
                <select id="percepcion_incluye_igv">
                    <option value="no" selected>No, está sin IGV / valor venta</option>
                    <option value="si">Sí, está con IGV incluido</option>
                </select>

                <label>Tasa IGV (%)</label>
                <input id="percepcion_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa percepción (%)</label>
                <input id="percepcion_tasa" type="number" step="0.01" value="2">
            </div>

            <div class="bloque crema">
                <h3>Retención</h3>

                <div class="nota mini">
                    <b>¿Quién retiene?</b><br>
                    El agente de retención, es decir, el comprador o usuario del servicio designado por SUNAT.
                    <br><br>
                    <b>¿A quién se retiene?</b><br>
                    Al proveedor, vendedor, constructor o prestador del servicio gravado con IGV.
                    <br><br>
                    <b>¿Cuándo se retiene?</b><br>
                    En el momento del pago.
                    <br><br>
                    <b>¿Qué documento sustenta?</b><br>
                    El comprobante de retención emitido por el agente.
                </div>

                <label>Comprobante</label>
                <input id="retencion_comprobante" value="F001-512">

                <label>Valor venta / importe de la operación</label>
                <input id="retencion_valor_venta" type="number" value="5762.71">

                <label>¿El importe de retención está con IGV?</label>
                <select id="retencion_incluye_igv">
                    <option value="no" selected>No, está sin IGV / valor venta</option>
                    <option value="si">Sí, está con IGV incluido</option>
                </select>

                <label>Tasa IGV (%)</label>
                <input id="retencion_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa retención (%)</label>
                <input id="retencion_tasa" type="number" step="0.01" value="3">
            </div>
        </div>
    </div>

    <div class="tarjeta">
        <h2>Cálculo de multa, gradualidad e intereses tributarios</h2>

        <p>
            Este módulo permite estimar una contingencia tributaria por multa e intereses.
            Es editable para fines académicos porque la sanción final depende del tipo de infracción,
            subsanación, régimen de gradualidad, fecha de pago, notificación y criterios vigentes.
        </p>

        <div class="grid">
            <div class="bloque rojo-suave">
                <h3>Datos para la multa</h3>

                <label>Tipo de infracción</label>
                <select id="tipo_multa" onchange="actualizarMultaSugerida()">
                    <option value="178_1">Art. 178 numeral 1 - Cifras o datos falsos / tributo omitido</option>
                    <option value="176_1">Art. 176 numeral 1 - No presentar declaración dentro del plazo</option>
                    <option value="solo_interes">Pago fuera de plazo - solo interés moratorio</option>
                    <option value="manual">Multa manual / caso especial</option>
                </select>

                <label>Base para multa</label>
                <select id="base_multa_tipo" onchange="actualizarBaseMulta()">
                    <option value="total_deuda">Total deuda tributaria calculada</option>
                    <option value="igv">IGV por pagar</option>
                    <option value="renta">Renta por pagar</option>
                    <option value="manual">Monto manual</option>
                    <option value="uit">UIT</option>
                </select>

                <label>Monto base de multa</label>
                <input id="base_multa" type="number" value="0">

                <label>UIT aplicable</label>
                <input id="uit_multa" type="number" value="5500">
            </div>

            <div class="bloque crema">
                <h3>Gradualidad e intereses</h3>

                <label>Porcentaje de multa (%)</label>
                <input id="porcentaje_multa" type="number" step="0.01" value="50">

                <label>Gradualidad / rebaja (%)</label>
                <select id="gradualidad_multa" onchange="actualizarGradualidadManual()">
                    <option value="0">Sin gradualidad</option>
                    <option value="95">Subsanación voluntaria con pago - 95%</option>
                    <option value="90">Subsanación voluntaria sin pago - 90%</option>
                    <option value="70">Subsanación inducida con pago - 70%</option>
                    <option value="60">Subsanación inducida sin pago - 60%</option>
                    <option value="manual">Porcentaje manual</option>
                </select>

                <label>Gradualidad manual (%)</label>
                <input id="gradualidad_manual" type="number" step="0.01" value="95">

                <label>Días de atraso</label>
                <input id="dias_atraso_multa" type="number" value="0">

                <label>Tasa de interés diaria (%)</label>
                <input id="tasa_interes_diaria" type="number" step="0.0001" value="0.03">
            </div>

            <div class="bloque verde-suave">
                <h3>Resultado de multa</h3>
                <div id="resultadoMulta" class="resultado">
                    La multa se calculará junto con la liquidación.
                </div>
            </div>
        </div>

        <div class="nota">
            Referencia académica: para el numeral 1 del artículo 178 del Código Tributario,
            se suele trabajar sobre el tributo omitido como base de cálculo de la multa.
            La gradualidad debe validarse según el supuesto concreto, la oportunidad de subsanación
            y la normativa vigente aplicable.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Cuadro de liquidación integral</h2>
        <div id="tablaLiquidacion">
            El cuadro se generará después del cálculo.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Resumen de tributos por pagar</h2>
        <div id="tablaResumen">
            El resumen se generará después del cálculo.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Periodos agregados al consolidado</h2>
        <div id="tablaMeses">
            Todavía no se agregaron meses al consolidado.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Mapa de contingencias tributarias</h2>
        <div id="contingencias">
            Las contingencias aparecerán después del cálculo.
        </div>
    </div>

    <div class="tarjeta">
        <h2>Criterios técnicos del simulador</h2>
        <div class="nota">
            El simulador permite indicar si los importes están con IGV o sin IGV.
            Si el importe está con IGV, la base se obtiene dividiendo el total entre 1 + tasa.
            Si el importe está sin IGV, se toma como base imponible y se calcula el IGV.
            El Excel profesional descarga una sola hoja consolidada con fórmulas visibles.
            El PDF PDT 0621 generado es un reporte auxiliar académico similar al formato SUNAT, no una declaración oficial.
        </div>
    </div>

    <div class="tarjeta institucional">
        <h2>Créditos académicos</h2>
        <p>
            Este aplicativo web fue desarrollado por las estudiantes del <b>Grupo 2</b> de la carrera de
            <b>Contabilidad y Finanzas</b> de la <b>Universidad Nacional de Trujillo – Filial Valle Jequetepeque</b>,
            como herramienta de apoyo en el ámbito tributario para el curso de <b>Tributación I</b>,
            dictado por la docente <b>Altamirano Salinas Marlene Lourdes</b>.
        </p>

        <h3>Integrantes</h3>
        <ul class="lista-integrantes">
            <li>Portales Pairazaman Noemi</li>
            <li>Terán Cabanillas Treisy</li>
            <li>Ramos Novoa Maria</li>
            <li>Vidaurre Rojas Melany</li>
            <li>Ramos Tejada Elsa</li>
        </ul>
    </div>

</div>

<footer>
    Universidad Nacional de Trujillo – Filial Valle Jequetepeque | Grupo 2 | Tributación I
</footer>

<script>
let ultimoCalculo = null;
let ultimaMulta = null;
let mesesConsolidados = [];

function numero(id) {
    const elemento = document.getElementById(id);
    if (!elemento) return 0;
    const valor = parseFloat(elemento.value);
    return isNaN(valor) ? 0 : valor;
}

function texto(id) {
    const elemento = document.getElementById(id);
    return elemento ? elemento.value : "";
}

function formato(n) {
    return Number(n || 0).toLocaleString("es-PE", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

function descomponerIGV(importe, incluyeIgv, tasaIgv) {
    let base = 0;
    let igv = 0;
    let total = 0;

    if (incluyeIgv === "si") {
        total = importe;
        base = importe / (1 + tasaIgv);
        igv = total - base;
    } else {
        base = importe;
        igv = base * tasaIgv;
        total = base + igv;
    }

    return {
        importeIngresado: importe,
        incluyeIgv: incluyeIgv,
        base: base,
        igv: igv,
        total: total
    };
}

function actualizarBaseRentaAutomatica() {
    const tasaIgv = numero("tasa_igv") / 100;
    const ventas = descomponerIGV(numero("ventas_gravadas"), texto("ventas_incluye_igv"), tasaIgv);
    const ventasNoGravadas = numero("ventas_no_gravadas");
    const ajuste = numero("ajuste_base_renta");

    document.getElementById("base_renta_auto").value = (ventas.base + ventasNoGravadas + ajuste).toFixed(2);
}

function actualizarRentaPorRegimen() {
    const regimen = texto("regimen");
    const tasa = document.getElementById("tasa_renta");

    if (regimen === "especial") {
        tasa.value = 1.5;
    } else if (regimen === "mype") {
        tasa.value = 1;
    } else if (regimen === "general") {
        tasa.value = 1.5;
    } else if (regimen === "rus") {
        tasa.value = 0;
    }
}

function actualizarMultaSugerida() {
    const tipo = texto("tipo_multa");
    const porcentaje = document.getElementById("porcentaje_multa");

    if (tipo === "178_1") {
        porcentaje.value = 50;
    } else if (tipo === "176_1") {
        porcentaje.value = 100;
        document.getElementById("base_multa_tipo").value = "uit";
    } else if (tipo === "solo_interes") {
        porcentaje.value = 0;
    }

    actualizarBaseMulta();
}

function actualizarBaseMulta() {
    const tipoBase = texto("base_multa_tipo");

    if (!ultimoCalculo) {
        return;
    }

    if (tipoBase === "total_deuda") {
        document.getElementById("base_multa").value = ultimoCalculo.totalDeudaTributaria.toFixed(2);
    } else if (tipoBase === "igv") {
        document.getElementById("base_multa").value = ultimoCalculo.igvPorPagar.toFixed(2);
    } else if (tipoBase === "renta") {
        document.getElementById("base_multa").value = ultimoCalculo.rentaPorPagar.toFixed(2);
    } else if (tipoBase === "uit") {
        document.getElementById("base_multa").value = numero("uit_multa").toFixed(2);
    }
}

function actualizarGradualidadManual() {
    const gradualidad = texto("gradualidad_multa");
    if (gradualidad !== "manual") {
        document.getElementById("gradualidad_manual").value = gradualidad;
    }
}

function calcularMulta() {
    if (ultimoCalculo) {
        actualizarBaseMulta();
    }

    const tipoMulta = texto("tipo_multa");
    const baseTipo = texto("base_multa_tipo");
    const baseMulta = numero("base_multa");
    const uit = numero("uit_multa");
    const porcentajeMulta = numero("porcentaje_multa") / 100;

    let gradualidad = 0;
    if (texto("gradualidad_multa") === "manual") {
        gradualidad = numero("gradualidad_manual") / 100;
    } else {
        gradualidad = Number(texto("gradualidad_multa") || 0) / 100;
    }

    const diasAtraso = numero("dias_atraso_multa");
    const tasaInteresDiaria = numero("tasa_interes_diaria") / 100;

    const multaBase = baseMulta * porcentajeMulta;
    const rebaja = multaBase * gradualidad;
    const multaRebajada = Math.max(multaBase - rebaja, 0);
    const interesMulta = multaRebajada * tasaInteresDiaria * diasAtraso;
    const totalMulta = multaRebajada + interesMulta;
    const totalContingencia = (ultimoCalculo ? ultimoCalculo.totalDeudaTributaria : 0) + totalMulta;

    ultimaMulta = {
        tipoMulta,
        baseTipo,
        baseMulta,
        uit,
        porcentajeMulta,
        gradualidad,
        diasAtraso,
        tasaInteresDiaria,
        multaBase,
        rebaja,
        multaRebajada,
        interesMulta,
        totalMulta,
        totalContingencia
    };

    document.getElementById("resultadoMulta").innerText =
        "CÁLCULO DE MULTA\\n\\n" +
        "Base de multa: S/ " + formato(baseMulta) + "\\n" +
        "Porcentaje de multa: " + formato(porcentajeMulta * 100) + "%\\n" +
        "Multa base: S/ " + formato(multaBase) + "\\n" +
        "Gradualidad aplicada: " + formato(gradualidad * 100) + "%\\n" +
        "Rebaja: S/ " + formato(rebaja) + "\\n" +
        "Multa rebajada: S/ " + formato(multaRebajada) + "\\n" +
        "Días de atraso: " + diasAtraso + "\\n" +
        "Interés de multa: S/ " + formato(interesMulta) + "\\n\\n" +
        "TOTAL MULTA + INTERÉS: S/ " + formato(totalMulta) + "\\n" +
        "TOTAL CONTINGENCIA: S/ " + formato(totalContingencia);

    return ultimaMulta;
}

function calcular() {
    const periodo = texto("periodo");

    const tasaIgv = numero("tasa_igv") / 100;

    const ventas = descomponerIGV(numero("ventas_gravadas"), texto("ventas_incluye_igv"), tasaIgv);
    const compras = descomponerIGV(numero("compras_gravadas"), texto("compras_incluye_igv"), tasaIgv);

    const ventasGravadasIngresadas = ventas.importeIngresado;
    const comprasGravadasIngresadas = compras.importeIngresado;

    const ventasGravadas = ventas.base;
    const comprasGravadas = compras.base;
    const ventasIncluyeIgv = ventas.incluyeIgv;
    const comprasIncluyeIgv = compras.incluyeIgv;

    const ventasNoGravadas = numero("ventas_no_gravadas");

    const saldoFavorIgvAnterior = numero("saldo_favor_igv_anterior");
    const percepcionesPeriodo = numero("percepciones_periodo");
    const percepcionesAnteriores = numero("percepciones_anteriores");
    const retencionesPeriodo = numero("retenciones_periodo");
    const retencionesAnteriores = numero("retenciones_anteriores");
    const detraccionesAplicadas = numero("detracciones_aplicadas");

    const regimen = texto("regimen");
    const ajusteBaseRenta = numero("ajuste_base_renta");

    const baseRenta = ventasGravadas + ventasNoGravadas + ajusteBaseRenta;
    document.getElementById("base_renta_auto").value = baseRenta.toFixed(2);

    const tasaRentaManual = numero("tasa_renta") / 100;
    const coeficienteRenta = numero("coeficiente_renta") / 100;
    const saldoFavorRentaAnterior = numero("saldo_favor_renta_anterior");
    const itanAplicado = numero("itan_aplicado");
    const pagosPreviosRenta = numero("pagos_previos_renta");
    const interesMoratorio = numero("interes_moratorio");

    const igvVentas = ventas.igv;
    const totalVentasGravadas = ventas.total;

    const igvCompras = compras.igv;
    const totalComprasGravadas = compras.total;

    const impuestoResultanteIgv = igvVentas - igvCompras;

    const totalPercepciones = percepcionesPeriodo + percepcionesAnteriores;
    const totalRetenciones = retencionesPeriodo + retencionesAnteriores;

    const tributoIgvAntesDetracciones =
        impuestoResultanteIgv
        - saldoFavorIgvAnterior
        - totalPercepciones
        - totalRetenciones;

    const igvPorPagarAntesDetracciones = Math.max(tributoIgvAntesDetracciones, 0);
    const saldoFavorIgv = Math.max(tributoIgvAntesDetracciones * -1, 0);

    const detraccionAplicadaReal = Math.min(igvPorPagarAntesDetracciones, detraccionesAplicadas);
    const igvPorPagar = Math.max(igvPorPagarAntesDetracciones - detraccionAplicadaReal, 0);
    const saldoDetraccionesNoAplicado = Math.max(detraccionesAplicadas - detraccionAplicadaReal, 0);

    let tasaRentaAplicada = tasaRentaManual;

    if (regimen === "general") {
        tasaRentaAplicada = Math.max(tasaRentaManual, coeficienteRenta);
    }

    if (regimen === "rus") {
        tasaRentaAplicada = 0;
    }

    const rentaCalculada = baseRenta * tasaRentaAplicada;

    const rentaAntesDeCreditos =
        rentaCalculada
        - saldoFavorRentaAnterior
        - itanAplicado
        - pagosPreviosRenta;

    const rentaPorPagar = Math.max(rentaAntesDeCreditos, 0);
    const saldoFavorRenta = Math.max(rentaAntesDeCreditos * -1, 0);

    const totalDeudaTributaria = igvPorPagar + rentaPorPagar + interesMoratorio;

    ultimoCalculo = {
        periodo,
        ventasGravadasIngresadas,
        comprasGravadasIngresadas,
        ventasIncluyeIgv,
        comprasIncluyeIgv,
        ventasGravadas,
        ventasNoGravadas,
        comprasGravadas,
        tasaIgv,
        igvVentas,
        igvCompras,
        totalVentasGravadas,
        totalComprasGravadas,
        impuestoResultanteIgv,
        saldoFavorIgvAnterior,
        totalPercepciones,
        totalRetenciones,
        percepcionesPeriodo,
        percepcionesAnteriores,
        retencionesPeriodo,
        retencionesAnteriores,
        detraccionesAplicadas,
        detraccionAplicadaReal,
        saldoDetraccionesNoAplicado,
        igvPorPagar,
        saldoFavorIgv,
        baseRenta,
        tasaRentaAplicada,
        rentaCalculada,
        saldoFavorRentaAnterior,
        itanAplicado,
        pagosPreviosRenta,
        rentaPorPagar,
        saldoFavorRenta,
        interesMoratorio,
        totalDeudaTributaria,
        regimen
    };

    calcularMulta();

    document.getElementById("resultado").innerText =
        "RESUMEN DE LIQUIDACIÓN - " + periodo + "\\n\\n" +
        "Ventas ingresadas: S/ " + formato(ventasGravadasIngresadas) + " (" + (ventasIncluyeIgv === "si" ? "con IGV incluido" : "sin IGV") + ")\\n" +
        "Base ventas gravadas: S/ " + formato(ventasGravadas) + "\\n" +
        "IGV de ventas: S/ " + formato(igvVentas) + "\\n" +
        "Total ventas gravadas: S/ " + formato(totalVentasGravadas) + "\\n\\n" +
        "Compras ingresadas: S/ " + formato(comprasGravadasIngresadas) + " (" + (comprasIncluyeIgv === "si" ? "con IGV incluido" : "sin IGV") + ")\\n" +
        "Base compras gravadas: S/ " + formato(comprasGravadas) + "\\n" +
        "Crédito fiscal de compras: S/ " + formato(igvCompras) + "\\n" +
        "Total compras gravadas: S/ " + formato(totalComprasGravadas) + "\\n\\n" +
        "Impuesto resultante IGV: S/ " + formato(impuestoResultanteIgv) + "\\n" +
        "Percepciones aplicadas: S/ " + formato(totalPercepciones) + "\\n" +
        "Retenciones aplicadas: S/ " + formato(totalRetenciones) + "\\n" +
        "Detracciones aplicadas como pago: S/ " + formato(detraccionAplicadaReal) + "\\n\\n" +
        "IGV por pagar: S/ " + formato(igvPorPagar) + "\\n" +
        "Saldo a favor IGV: S/ " + formato(saldoFavorIgv) + "\\n\\n" +
        "Base renta automática: S/ " + formato(baseRenta) + "\\n" +
        "Pago a cuenta de renta calculado: S/ " + formato(rentaCalculada) + "\\n" +
        "Renta mensual por pagar: S/ " + formato(rentaPorPagar) + "\\n" +
        "Saldo a favor de renta: S/ " + formato(saldoFavorRenta) + "\\n\\n" +
        "TOTAL DEUDA TRIBUTARIA: S/ " + formato(totalDeudaTributaria) + "\\n" +
        "TOTAL MULTA + INTERÉS: S/ " + formato(ultimaMulta ? ultimaMulta.totalMulta : 0);

    generarTablaLiquidacion(ultimoCalculo);
    generarResumen(ultimoCalculo);
    generarContingencias(ultimoCalculo);
}

function generarTablaLiquidacion(d) {
    document.getElementById("tablaLiquidacion").innerHTML = `
        <table>
            <tr>
                <th>Concepto</th>
                <th>Importe ingresado / base</th>
                <th>IGV / tasa / crédito</th>
                <th>Total / resultado</th>
            </tr>

            <tr class="subtitulo">
                <td colspan="4">LIQUIDACIÓN DEL IGV</td>
            </tr>

            <tr>
                <td>Ventas gravadas ingresadas (${d.ventasIncluyeIgv === "si" ? "con IGV incluido" : "sin IGV"})</td>
                <td>S/ ${formato(d.ventasGravadasIngresadas)}</td>
                <td>S/ ${formato(d.igvVentas)}</td>
                <td>S/ ${formato(d.totalVentasGravadas)}</td>
            </tr>

            <tr>
                <td>Base imponible de ventas gravadas</td>
                <td>S/ ${formato(d.ventasGravadas)}</td>
                <td>${formato(d.tasaIgv * 100)}%</td>
                <td></td>
            </tr>

            <tr>
                <td>Ventas no gravadas</td>
                <td>S/ ${formato(d.ventasNoGravadas)}</td>
                <td>-</td>
                <td>S/ ${formato(d.ventasNoGravadas)}</td>
            </tr>

            <tr>
                <td>Compras gravadas ingresadas (${d.comprasIncluyeIgv === "si" ? "con IGV incluido" : "sin IGV"})</td>
                <td>S/ ${formato(d.comprasGravadasIngresadas)}</td>
                <td>S/ ${formato(d.igvCompras)}</td>
                <td>S/ ${formato(d.totalComprasGravadas)}</td>
            </tr>

            <tr>
                <td>Base imponible de compras gravadas</td>
                <td>S/ ${formato(d.comprasGravadas)}</td>
                <td>${formato(d.tasaIgv * 100)}%</td>
                <td></td>
            </tr>

            <tr>
                <td><b>Impuesto resultante o saldo a favor</b></td>
                <td></td>
                <td><b>S/ ${formato(d.impuestoResultanteIgv)}</b></td>
                <td></td>
            </tr>

            <tr>
                <td>Saldo a favor IGV periodo anterior</td>
                <td></td>
                <td>S/ ${formato(d.saldoFavorIgvAnterior)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Percepciones aplicadas</td>
                <td></td>
                <td>S/ ${formato(d.totalPercepciones)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Retenciones aplicadas</td>
                <td></td>
                <td>S/ ${formato(d.totalRetenciones)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Detracciones aplicadas como pago</td>
                <td></td>
                <td>S/ ${formato(d.detraccionAplicadaReal)}</td>
                <td></td>
            </tr>

            <tr>
                <td><b>IGV por pagar</b></td>
                <td></td>
                <td></td>
                <td class="${d.igvPorPagar > 0 ? "positivo" : "negativo"}"><b>S/ ${formato(d.igvPorPagar)}</b></td>
            </tr>

            <tr>
                <td><b>Saldo de IGV a favor</b></td>
                <td></td>
                <td></td>
                <td class="negativo"><b>S/ ${formato(d.saldoFavorIgv)}</b></td>
            </tr>

            <tr class="subtitulo">
                <td colspan="4">IMPUESTO A LA RENTA MENSUAL</td>
            </tr>

            <tr>
                <td>Base de renta automática</td>
                <td>S/ ${formato(d.baseRenta)}</td>
                <td>${formato(d.tasaRentaAplicada * 100)}%</td>
                <td>S/ ${formato(d.rentaCalculada)}</td>
            </tr>

            <tr>
                <td>Saldo a favor renta anterior / DDJJ anual</td>
                <td></td>
                <td>S/ ${formato(d.saldoFavorRentaAnterior)}</td>
                <td></td>
            </tr>

            <tr>
                <td>ITAN aplicado</td>
                <td></td>
                <td>S/ ${formato(d.itanAplicado)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Pagos previos de renta</td>
                <td></td>
                <td>S/ ${formato(d.pagosPreviosRenta)}</td>
                <td></td>
            </tr>

            <tr>
                <td><b>Renta mensual por pagar</b></td>
                <td></td>
                <td></td>
                <td class="${d.rentaPorPagar > 0 ? "positivo" : "negativo"}"><b>S/ ${formato(d.rentaPorPagar)}</b></td>
            </tr>

            <tr>
                <td><b>Saldo de renta a favor</b></td>
                <td></td>
                <td></td>
                <td class="negativo"><b>S/ ${formato(d.saldoFavorRenta)}</b></td>
            </tr>

            <tr class="subtitulo">
                <td colspan="4">TOTAL DEUDA TRIBUTARIA Y MULTA</td>
            </tr>

            <tr>
                <td>Interés moratorio u otros cargos</td>
                <td></td>
                <td></td>
                <td>S/ ${formato(d.interesMoratorio)}</td>
            </tr>

            <tr>
                <td><b>Total deuda tributaria</b></td>
                <td></td>
                <td></td>
                <td class="positivo"><b>S/ ${formato(d.totalDeudaTributaria)}</b></td>
            </tr>

            <tr>
                <td><b>Total multa + interés</b></td>
                <td></td>
                <td></td>
                <td class="positivo"><b>S/ ${formato(ultimaMulta ? ultimaMulta.totalMulta : 0)}</b></td>
            </tr>
        </table>
    `;
}

function generarResumen(d) {
    document.getElementById("tablaResumen").innerHTML = `
        <table>
            <tr>
                <th>Tributo / Concepto</th>
                <th>Importe a pagar</th>
                <th>Saldo a favor</th>
            </tr>
            <tr>
                <td>IGV</td>
                <td>S/ ${formato(d.igvPorPagar)}</td>
                <td>S/ ${formato(d.saldoFavorIgv)}</td>
            </tr>
            <tr>
                <td>Impuesto a la Renta</td>
                <td>S/ ${formato(d.rentaPorPagar)}</td>
                <td>S/ ${formato(d.saldoFavorRenta)}</td>
            </tr>
            <tr>
                <td>Interés moratorio / otros cargos</td>
                <td>S/ ${formato(d.interesMoratorio)}</td>
                <td>-</td>
            </tr>
            <tr>
                <td>Multa + interés de multa</td>
                <td>S/ ${formato(ultimaMulta ? ultimaMulta.totalMulta : 0)}</td>
                <td>-</td>
            </tr>
            <tr>
                <td><b>TOTAL CONTINGENCIA</b></td>
                <td class="positivo"><b>S/ ${formato((ultimaMulta ? ultimaMulta.totalMulta : 0) + d.totalDeudaTributaria)}</b></td>
                <td>-</td>
            </tr>
        </table>
    `;
}

function generarContingencias(d) {
    let html = "";

    if (d.ventasGravadas === 0) {
        html += `<div class="alerta"><b>Riesgo:</b> No se registraron ventas gravadas. Verificar si corresponde declarar IGV.</div>`;
    }

    if (d.comprasGravadas > d.ventasGravadas) {
        html += `<div class="alerta"><b>Riesgo:</b> Las compras gravadas superan las ventas gravadas. Revisar causalidad, sustento y derecho al crédito fiscal.</div>`;
    }

    if (d.saldoFavorIgv > 0) {
        html += `<div class="ok"><b>Control:</b> Se genera saldo a favor de IGV. Debe arrastrarse correctamente al siguiente periodo.</div>`;
    }

    if (d.totalPercepciones > 0) {
        html += `<div class="ok"><b>Control:</b> Existen percepciones aplicadas. Verificar constancias, periodo de aplicación y saldo no aplicado.</div>`;
    }

    if (d.totalRetenciones > 0) {
        html += `<div class="ok"><b>Control:</b> Existen retenciones aplicadas. Verificar comprobantes de retención y cruce con facturas.</div>`;
    }

    if (d.detraccionAplicadaReal > 0) {
        html += `<div class="ok"><b>Control:</b> Se aplicaron detracciones como pago. Verificar constancias de depósito y disponibilidad en cuenta de detracciones.</div>`;
    }

    if (d.igvPorPagar > 0 && d.detraccionAplicadaReal === 0) {
        html += `<div class="alerta"><b>Contingencia:</b> Existe IGV por pagar sin aplicación de detracciones. Revisar si existen fondos disponibles para pago.</div>`;
    }

    if (d.ventasIncluyeIgv === "si" || d.comprasIncluyeIgv === "si") {
        html += `<div class="ok"><b>Control:</b> El sistema separó automáticamente base imponible e IGV porque se ingresaron importes con IGV incluido.</div>`;
    }

    if (d.regimen === "manual") {
        html += `<div class="alerta"><b>Advertencia:</b> La tasa de renta fue ingresada manualmente. Validar régimen tributario, coeficiente y porcentaje aplicable.</div>`;
    }

    if (d.itanAplicado > 0 && d.rentaPorPagar === 0) {
        html += `<div class="ok"><b>Control:</b> El ITAN aplicado cubrió total o parcialmente el pago a cuenta de renta.</div>`;
    }

    if (d.saldoDetraccionesNoAplicado > 0) {
        html += `<div class="ok"><b>Control:</b> Existe saldo de detracciones no aplicado por S/ ${formato(d.saldoDetraccionesNoAplicado)}.</div>`;
    }

    if (ultimaMulta && ultimaMulta.totalMulta > 0) {
        html += `<div class="alerta"><b>Multa:</b> Se calculó una multa más interés por S/ ${formato(ultimaMulta.totalMulta)}. Verificar infracción, gradualidad y fecha de subsanación.</div>`;
    }

    if (ultimaMulta && ultimaMulta.diasAtraso > 0) {
        html += `<div class="alerta"><b>Interés:</b> Se declararon ${ultimaMulta.diasAtraso} días de atraso. Validar TIM diaria y fecha real de pago.</div>`;
    }

    const situacionSpot = texto("spot_situacion");
    if (situacionSpot === "Fuera de plazo" || situacionSpot === "Pendiente") {
        html += `<div class="alerta"><b>SPOT:</b> El depósito de detracción figura como ${situacionSpot}. Revisar oportunidad del depósito y uso del crédito fiscal o gasto.</div>`;
    }

    if (html === "") {
        html = `<div class="ok"><b>Sin contingencias relevantes:</b> La liquidación no presenta alertas críticas según los parámetros ingresados.</div>`;
    }

    document.getElementById("contingencias").innerHTML = html;
}

function agregarMesAlConsolidado() {
    calcular();

    if (!ultimoCalculo) {
        alert("Primero debe calcular la liquidación.");
        return;
    }

    const registro = JSON.parse(JSON.stringify(ultimoCalculo));
    registro.multa = ultimaMulta ? JSON.parse(JSON.stringify(ultimaMulta)) : null;
    mesesConsolidados.push(registro);
    renderizarMesesConsolidados();
    alert("Periodo agregado al consolidado.");
}

function renderizarMesesConsolidados() {
    if (mesesConsolidados.length === 0) {
        document.getElementById("tablaMeses").innerText = "Todavía no se agregaron meses al consolidado.";
        return;
    }

    let html = `
        <table>
            <tr>
                <th>Periodo</th>
                <th>Base ventas gravadas</th>
                <th>IGV por pagar</th>
                <th>Saldo IGV</th>
                <th>Renta por pagar</th>
                <th>Multa + interés</th>
                <th>Total contingencia</th>
            </tr>
    `;

    mesesConsolidados.forEach(m => {
        const multa = m.multa ? m.multa.totalMulta : 0;
        html += `
            <tr>
                <td>${m.periodo}</td>
                <td>S/ ${formato(m.ventasGravadas)}</td>
                <td>S/ ${formato(m.igvPorPagar)}</td>
                <td>S/ ${formato(m.saldoFavorIgv)}</td>
                <td>S/ ${formato(m.rentaPorPagar)}</td>
                <td>S/ ${formato(multa)}</td>
                <td>S/ ${formato(m.totalDeudaTributaria + multa)}</td>
            </tr>
        `;
    });

    html += `</table>`;
    document.getElementById("tablaMeses").innerHTML = html;
}

async function descargarExcelProfesional() {
    try {
        if (!window.ExcelJS) {
            alert("No se cargó ExcelJS. Revisa tu conexión a internet y vuelve a intentar.");
            return;
        }

        if (!ultimoCalculo && mesesConsolidados.length === 0) {
            alert("Primero debe calcular la liquidación.");
            return;
        }

        if (mesesConsolidados.length === 0 && ultimoCalculo) {
            agregarMesAlConsolidado();
        }

        const workbook = new ExcelJS.Workbook();
        workbook.creator = "Grupo 2 - Tributación I";
        workbook.created = new Date();
        workbook.calcProperties.fullCalcOnLoad = true;

        const ws = workbook.addWorksheet("Liquidacion_Integral");

        ws.columns = [
            { header: "Periodo / Sección", width: 28 },
            { header: "Concepto", width: 52 },
            { header: "Importe ingresado / base", width: 20 },
            { header: "Tasa", width: 14 },
            { header: "IGV / Crédito", width: 18 },
            { header: "Resultado", width: 18 },
            { header: "Observación", width: 62 }
        ];

        const moneda = '"S/ " #,##0.00';
        const porcentaje = '0.00%';
        const azul = '1F4E79';
        const azulSuave = 'EAF3F8';
        const verdeSuave = 'EAF7F0';
        const lilaSuave = 'F3EFFB';
        const crema = 'FFF8EC';
        const blanco = 'FFFFFF';
        const bordeColor = 'B7C9D6';

        function borde() {
            return {
                top: { style: 'thin', color: { argb: bordeColor } },
                left: { style: 'thin', color: { argb: bordeColor } },
                bottom: { style: 'thin', color: { argb: bordeColor } },
                right: { style: 'thin', color: { argb: bordeColor } }
            };
        }

        function pintarFila(row, color, fontColor = '000000', bold = true) {
            row.eachCell(cell => {
                cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: color } };
                cell.font = { bold: bold, color: { argb: fontColor } };
                cell.alignment = { horizontal: 'center', vertical: 'middle', wrapText: true };
                cell.border = borde();
            });
        }

        function titulo(textoTitulo) {
            const row = ws.addRow([textoTitulo]);
            ws.mergeCells(row.number, 1, row.number, 7);
            const cell = ws.getCell(row.number, 1);
            cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: azul } };
            cell.font = { bold: true, color: { argb: blanco }, size: 13 };
            cell.alignment = { horizontal: 'center', vertical: 'middle' };
            cell.border = borde();
            row.height = 24;
        }

        function subtitulo(textoSubtitulo, color = azulSuave) {
            const row = ws.addRow([textoSubtitulo]);
            ws.mergeCells(row.number, 1, row.number, 7);
            const cell = ws.getCell(row.number, 1);
            cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: color } };
            cell.font = { bold: true, color: { argb: '173B5C' } };
            cell.alignment = { horizontal: 'left', vertical: 'middle' };
            cell.border = borde();
        }

        function encabezarTabla() {
            const row = ws.addRow([
                "Periodo / Sección",
                "Concepto",
                "Importe ingresado / base",
                "Tasa",
                "IGV / Crédito",
                "Resultado",
                "Observación"
            ]);
            pintarFila(row, azul, blanco, true);
        }

        function aplicarFormato() {
            ws.eachRow(row => {
                row.eachCell(cell => {
                    cell.border = borde();
                    cell.alignment = { vertical: 'middle', wrapText: true };
                });
            });

            for (let i = 1; i <= ws.rowCount; i++) {
                ws.getCell(i, 3).numFmt = moneda;
                ws.getCell(i, 4).numFmt = porcentaje;
                ws.getCell(i, 5).numFmt = moneda;
                ws.getCell(i, 6).numFmt = moneda;
            }
        }

        titulo("LIQUIDACIÓN INTEGRAL TRIBUTARIA - CONSOLIDADO");

        ws.addRow(["Datos del contribuyente", "RUC", texto("ruc_contribuyente"), "", "", "", ""]);
        ws.addRow(["Datos del contribuyente", "Razón social", texto("razon_social_contribuyente"), "", "", "", ""]);
        ws.addRow(["Datos del contribuyente", "Régimen tributario", texto("regimen"), "", "", "", ""]);
        ws.addRow([]);

        subtitulo("1. LIQUIDACIÓN MENSUAL CONSOLIDADA", verdeSuave);
        encabezarTabla();

        const inicioMeses = ws.rowCount + 1;

        mesesConsolidados.forEach((m) => {
            const f = ws.rowCount + 1;

            ws.addRow([m.periodo, "Ventas gravadas ingresadas", m.ventasGravadasIngresadas, "", "", "", m.ventasIncluyeIgv === "si" ? "Importe con IGV incluido" : "Importe sin IGV / base imponible"]);
            ws.addRow([m.periodo, "Base ventas gravadas", "", "", "", { formula: m.ventasIncluyeIgv === "si" ? `C${f}/(1+${m.tasaIgv})` : `C${f}`, result: m.ventasGravadas }, "Si está con IGV: importe / (1 + tasa)"]);
            ws.addRow([m.periodo, "IGV de ventas", "", m.tasaIgv, "", { formula: `F${f + 1}*D${f + 2}`, result: m.igvVentas }, "Base ventas x tasa IGV"]);
            ws.addRow([m.periodo, "Total ventas gravadas", "", "", "", { formula: `F${f + 1}+F${f + 2}`, result: m.totalVentasGravadas }, "Base + IGV"]);
            ws.addRow([m.periodo, "Ventas no gravadas", m.ventasNoGravadas, "", "", "", "Informativo"]);

            ws.addRow([m.periodo, "Compras gravadas ingresadas", m.comprasGravadasIngresadas, "", "", "", m.comprasIncluyeIgv === "si" ? "Importe con IGV incluido" : "Importe sin IGV / base imponible"]);
            ws.addRow([m.periodo, "Base compras gravadas", "", "", "", { formula: m.comprasIncluyeIgv === "si" ? `C${f + 5}/(1+${m.tasaIgv})` : `C${f + 5}`, result: m.comprasGravadas }, "Si está con IGV: importe / (1 + tasa)"]);
            ws.addRow([m.periodo, "Crédito fiscal compras", "", m.tasaIgv, "", { formula: `F${f + 6}*D${f + 7}`, result: m.igvCompras }, "Base compras x tasa IGV"]);
            ws.addRow([m.periodo, "Total compras gravadas", "", "", "", { formula: `F${f + 6}+F${f + 7}`, result: m.totalComprasGravadas }, "Base + IGV"]);

            ws.addRow([m.periodo, "Impuesto resultante IGV", "", "", "", { formula: `F${f + 2}-F${f + 7}`, result: m.impuestoResultanteIgv }, "IGV ventas - crédito fiscal"]);
            ws.addRow([m.periodo, "Saldo a favor IGV anterior", m.saldoFavorIgvAnterior, "", "", "", "Saldo arrastrado"]);
            ws.addRow([m.periodo, "Percepciones aplicadas", m.totalPercepciones, "", "", "", "Periodo + anteriores"]);
            ws.addRow([m.periodo, "Retenciones aplicadas", m.totalRetenciones, "", "", "", "Periodo + anteriores"]);
            ws.addRow([m.periodo, "Tributo IGV antes de detracciones", "", "", "", { formula: `F${f + 9}-C${f + 10}-C${f + 11}-C${f + 12}`, result: m.impuestoResultanteIgv - m.saldoFavorIgvAnterior - m.totalPercepciones - m.totalRetenciones }, "Resultado previo"]);
            ws.addRow([m.periodo, "Detracciones aplicadas", m.detraccionAplicadaReal, "", "", "", "SPOT aplicado como pago"]);
            ws.addRow([m.periodo, "IGV por pagar", "", "", "", { formula: `MAX(F${f + 13}-C${f + 14},0)`, result: m.igvPorPagar }, "Deuda IGV"]);
            ws.addRow([m.periodo, "Saldo a favor IGV", "", "", "", { formula: `MAX(F${f + 13}*-1,0)`, result: m.saldoFavorIgv }, "Saldo siguiente periodo"]);

            ws.addRow([m.periodo, "Base renta automática", "", "", "", { formula: `F${f + 1}+C${f + 4}`, result: m.baseRenta }, "Base ventas gravadas + ventas no gravadas + ajuste"]);
            ws.addRow([m.periodo, "Tasa renta aplicada", "", m.tasaRentaAplicada, "", "", "Tasa según régimen o coeficiente"]);
            ws.addRow([m.periodo, "Pago a cuenta renta calculado", "", "", "", { formula: `F${f + 17}*D${f + 18}`, result: m.rentaCalculada }, "Base renta x tasa"]);
            ws.addRow([m.periodo, "Saldo a favor renta anterior", m.saldoFavorRentaAnterior, "", "", "", "Saldo a favor / DDJJ anual"]);
            ws.addRow([m.periodo, "ITAN aplicado", m.itanAplicado, "", "", "", "Crédito contra renta"]);
            ws.addRow([m.periodo, "Pagos previos renta", m.pagosPreviosRenta, "", "", "", "Pagos efectuados"]);
            ws.addRow([m.periodo, "Renta por pagar", "", "", "", { formula: `MAX(F${f + 19}-C${f + 20}-C${f + 21}-C${f + 22},0)`, result: m.rentaPorPagar }, "Deuda renta"]);
            ws.addRow([m.periodo, "Saldo a favor renta", "", "", "", { formula: `MAX((F${f + 19}-C${f + 20}-C${f + 21}-C${f + 22})*-1,0)`, result: m.saldoFavorRenta }, "Saldo renta"]);
            ws.addRow([m.periodo, "Interés moratorio / otros cargos", m.interesMoratorio, "", "", "", "Si corresponde"]);
            ws.addRow([m.periodo, "TOTAL DEUDA TRIBUTARIA", "", "", "", { formula: `F${f + 15}+F${f + 23}+C${f + 25}`, result: m.totalDeudaTributaria }, "IGV + renta + intereses"]);

            const fm = ws.rowCount + 1;
            const mu = m.multa || {baseMulta:0, porcentajeMulta:0, multaBase:0, gradualidad:0, rebaja:0, multaRebajada:0, diasAtraso:0, tasaInteresDiaria:0, interesMulta:0, totalMulta:0};

            ws.addRow([m.periodo, "Base de multa", mu.baseMulta, "", "", "", "Base seleccionada para sanción"]);
            ws.addRow([m.periodo, "Porcentaje de multa", "", mu.porcentajeMulta, "", "", "Porcentaje editable"]);
            ws.addRow([m.periodo, "Multa base", "", "", "", { formula: `C${fm}*D${fm + 1}`, result: mu.multaBase }, "Base x porcentaje"]);
            ws.addRow([m.periodo, "Gradualidad", "", mu.gradualidad, "", "", "Rebaja"]);
            ws.addRow([m.periodo, "Rebaja", "", "", "", { formula: `F${fm + 2}*D${fm + 3}`, result: mu.rebaja }, "Multa base x gradualidad"]);
            ws.addRow([m.periodo, "Multa rebajada", "", "", "", { formula: `MAX(F${fm + 2}-F${fm + 4},0)`, result: mu.multaRebajada }, "Multa menos rebaja"]);
            ws.addRow([m.periodo, "Días de atraso", mu.diasAtraso, "", "", "", "Días"]);
            ws.addRow([m.periodo, "Tasa interés diaria", "", mu.tasaInteresDiaria, "", "", "Tasa diaria"]);
            ws.addRow([m.periodo, "Interés de multa", "", "", "", { formula: `F${fm + 5}*C${fm + 6}*D${fm + 7}`, result: mu.interesMulta }, "Multa rebajada x días x tasa"]);
            ws.addRow([m.periodo, "TOTAL MULTA + INTERÉS", "", "", "", { formula: `F${fm + 5}+F${fm + 8}`, result: mu.totalMulta }, "Multa rebajada + interés"]);
            ws.addRow([m.periodo, "TOTAL CONTINGENCIA", "", "", "", { formula: `F${f + 26}+F${fm + 9}`, result: m.totalDeudaTributaria + mu.totalMulta }, "Deuda tributaria + multa"]);

            ws.addRow([]);
        });

        const finMeses = ws.rowCount;

        subtitulo("2. RESUMEN CONSOLIDADO", lilaSuave);
        encabezarTabla();

        ws.addRow(["Consolidado", "Total IGV por pagar", "", "", "", { formula: `SUMIF(B${inicioMeses}:B${finMeses},"IGV por pagar",F${inicioMeses}:F${finMeses})` }, "Suma mensual"]);
        ws.addRow(["Consolidado", "Total renta por pagar", "", "", "", { formula: `SUMIF(B${inicioMeses}:B${finMeses},"Renta por pagar",F${inicioMeses}:F${finMeses})` }, "Suma mensual"]);
        ws.addRow(["Consolidado", "Total deuda tributaria", "", "", "", { formula: `SUMIF(B${inicioMeses}:B${finMeses},"TOTAL DEUDA TRIBUTARIA",F${inicioMeses}:F${finMeses})` }, "Total general"]);
        ws.addRow(["Consolidado", "Total multa + interés", "", "", "", { formula: `SUMIF(B${inicioMeses}:B${finMeses},"TOTAL MULTA + INTERÉS",F${inicioMeses}:F${finMeses})` }, "Total multas"]);
        ws.addRow(["Consolidado", "Total contingencia", "", "", "", { formula: `SUMIF(B${inicioMeses}:B${finMeses},"TOTAL CONTINGENCIA",F${inicioMeses}:F${finMeses})` }, "Deuda + multas"]);

        aplicarFormato();

        ws.eachRow((row) => {
            const c1 = String(row.getCell(1).value || "");
            const c2 = String(row.getCell(2).value || "");

            if (c1.includes("LIQUIDACIÓN") || c1.includes("RESUMEN")) {
                row.eachCell(cell => {
                    cell.font = { bold: true };
                });
            }

            if (c2.includes("TOTAL") || c2.includes("por pagar") || c2.includes("Multa")) {
                row.eachCell(cell => {
                    cell.font = { bold: true };
                    cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: crema } };
                });
            }
        });

        ws.views = [{ state: 'frozen', ySplit: 1 }];

        const buffer = await workbook.xlsx.writeBuffer();

        const blob = new Blob([buffer], {
            type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        });

        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "liquidacion_integral_consolidada.xlsx";
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);

    } catch (error) {
        console.error(error);
        alert("Error al generar el Excel: " + error.message);
    }
}

function generarPDT0621PDF() {
    if (!ultimoCalculo) {
        alert("Primero debe calcular la liquidación.");
        return;
    }

    const { jsPDF } = window.jspdf;
    const doc = new jsPDF("l", "mm", "a4");
    const d = ultimoCalculo;

    const ruc = texto("ruc_contribuyente");
    const razonSocial = texto("razon_social_contribuyente");
    const numeroOrden = texto("numero_orden");
    const tipoDeclaracion = texto("tipo_declaracion");
    const fechaPresentacion = texto("fecha_presentacion");
    const tipoMoneda = texto("tipo_moneda");

    const c = {
        100: d.ventasGravadas,
        101: d.igvVentas,
        105: d.ventasNoGravadas,
        107: d.comprasGravadas,
        108: d.igvCompras,
        131: d.igvVentas,
        178: d.igvCompras,
        301: d.baseRenta,
        312: d.rentaCalculada,
        380: numero("coeficiente_renta"),
        315: d.tasaRentaAplicada * 100,
        140: d.impuestoResultanteIgv,
        145: d.saldoFavorIgvAnterior,
        184: d.impuestoResultanteIgv - d.saldoFavorIgvAnterior,
        171: d.percepcionesPeriodo,
        168: d.percepcionesAnteriores,
        164: Math.max((d.percepcionesPeriodo + d.percepcionesAnteriores) - Math.max(d.impuestoResultanteIgv, 0), 0),
        179: d.retencionesPeriodo,
        176: d.retencionesAnteriores,
        165: d.saldoFavorIgv,
        681: d.igvPorPagar,
        185: d.detraccionAplicadaReal,
        187: 0,
        188: d.igvPorPagar,
        302: d.rentaCalculada,
        303: d.saldoFavorRentaAnterior,
        304: d.rentaCalculada - d.saldoFavorRentaAnterior,
        326: 0,
        327: 0,
        347: 0,
        305: 0,
        328: d.itanAplicado,
        682: d.rentaPorPagar,
        317: d.pagosPreviosRenta,
        319: d.interesMoratorio,
        324: d.rentaPorPagar + d.interesMoratorio
    };

    function money(value) {
        const n = Number(value || 0);
        if (n === 0) return "-";
        return n.toLocaleString("es-PE", {
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        });
    }

    function text(txt, x, y, size = 6, bold = false, align = "left") {
        doc.setFont("helvetica", bold ? "bold" : "normal");
        doc.setFontSize(size);
        doc.text(String(txt), x, y, { align });
    }

    function box(x, y, w, h) {
        doc.rect(x, y, w, h);
    }

    function cell(x, y, w, h, txt = "", size = 5.8, bold = false, align = "left") {
        box(x, y, w, h);
        if (txt !== "") {
            let tx = x + 1.5;
            if (align === "center") tx = x + w / 2;
            if (align === "right") tx = x + w - 1.5;
            text(txt, tx, y + h - 1.6, size, bold, align);
        }
    }

    function valueCell(x, y, w, h, value) {
        cell(x, y, w, h, money(value), 7.2, true, "right");
    }

    function titleCell(x, y, w, h, txt) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(5.6);
        box(x, y, w, h);
        doc.text(txt, x + w / 2, y + h - 1.7, { align: "center" });
    }

    function header(pageNumber) {
        doc.setLineWidth(0.25);

        box(8, 8, 44, 32);
        text("SUNAT", 30, 16, 13, true, "center");
        text("DECLARACIÓN PAGO", 30, 25, 7, false, "center");
        text("0621", 30, 35, 8, true, "center");

        box(52, 8, 190, 8);
        text("PDT IGV - RENTA MENSUAL", 147, 13.5, 6, true, "center");

        box(242, 8, 47, 32);
        text("Copia para el contribuyente", 265.5, 18, 5, false, "center");
        text("(Pág. " + pageNumber + ")", 265.5, 23, 5, false, "center");

        cell(52, 16, 35, 6, "RUC", 5.3, true);
        cell(87, 16, 155, 6, ruc, 5.3);

        cell(52, 22, 35, 6, "Razón Social", 5.3, true);
        cell(87, 22, 120, 6, razonSocial, 5.1);
        cell(207, 22, 25, 6, "Periodo", 5.3, true, "center");
        cell(232, 22, 10, 6, d.periodo, 5.1, false, "center");

        cell(52, 28, 35, 6, "Número Orden", 5.3, true);
        cell(87, 28, 120, 6, numeroOrden, 5.1);
        cell(207, 28, 25, 6, "Fecha", 5.3, true, "center");
        cell(232, 28, 10, 6, fechaPresentacion, 5.1, false, "center");

        cell(52, 34, 35, 6, "Tipo Declaración", 5.3, true);
        cell(87, 34, 120, 6, tipoDeclaracion, 5.1);
        cell(207, 34, 25, 6, "Moneda", 5.3, true, "center");
        cell(232, 34, 10, 6, tipoMoneda, 5.1, false, "center");
    }

    function pageOne() {
        header(1);

        text("IGV VENTAS", 8, 54, 6.8, true);

        titleCell(178, 53, 104, 6, "IGV CUENTA PROPIA");
        titleCell(178, 59, 52, 5, "BASE");
        titleCell(230, 59, 52, 5, "TRIBUTO");

        let y = 64;
        const rowsVentas = [
            ["Ventas Netas", "100", c[100], "101", c[101]],
            ["Ventas Netas Gravadas Ley N° 31556", "154", "", "155", ""],
            ["Descuentos / devoluciones de Ventas", "102", "", "103", ""],
            ["Ventas de bienes Ley 27037", "160", "", "161", ""],
            ["Descuentos y devoluciones Ley 27037", "162", "", "163", ""],
            ["Exportaciones Facturadas", "106", "", "", ""],
            ["Exportaciones Embarcadas", "127", "", "", ""],
            ["Ventas no Gravadas", "105", c[105], "", ""],
            ["Ventas no Gravadas sin efecto ratio", "109", "", "", ""],
            ["Otras ventas", "112", "", "", ""]
        ];

        rowsVentas.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.8);
            cell(148, y, 13, 5, r[1], 5, true, "center");
            valueCell(161, y, 69, 5, r[2]);
            cell(230, y, 13, 5, r[3], 5, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        cell(8, y, 222, 5, "Total", 5, true);
        cell(230, y, 13, 5, "131", 5, true, "center");
        valueCell(243, y, 39, 5, c[131]);

        y += 13;
        text("IGV COMPRAS", 8, y, 6.8, true);
        y += 6;

        titleCell(178, y - 1, 104, 6, "IGV CUENTA PROPIA");
        titleCell(178, y + 5, 52, 5, "BASE");
        titleCell(230, y + 5, 52, 5, "TRIBUTO");
        y += 10;

        const rowsCompras = [
            ["Compras destinadas a ventas gravadas exclusivamente", "107", c[107], "108", c[108]],
            ["Compras Ley N° 31556", "156", "", "157", ""],
            ["Compras para ventas gravadas y no gravadas", "110", "", "111", ""],
            ["Compras para ventas no gravadas exclusivamente", "113", "", "", ""],
            ["Compras importadas gravadas exclusivamente", "114", "", "115", ""],
            ["Compras importadas gravadas y no gravadas", "116", "", "117", ""],
            ["Compras importadas no gravadas exclusivamente", "119", "", "", ""],
            ["Compras internas no gravadas", "120", "", "", ""],
            ["Compras importadas no gravadas", "122", "", "", ""]
        ];

        rowsCompras.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.7);
            cell(148, y, 13, 5, r[1], 5, true, "center");
            valueCell(161, y, 69, 5, r[2]);
            cell(230, y, 13, 5, r[3], 5, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        cell(8, y, 222, 5, "TOTAL", 5, true);
        cell(230, y, 13, 5, "178", 5, true, "center");
        valueCell(243, y, 39, 5, c[178]);

        y += 12;
        text("RENTA", 8, y, 6.8, true);
        y += 7;

        titleCell(178, y - 1, 104, 6, "RENTA");
        titleCell(178, y + 5, 52, 5, "BASE");
        titleCell(230, y + 5, 52, 5, "TRIBUTO");
        y += 10;

        const rowsRenta = [
            ["Ingresos Netos", "301", c[301], "312", c[312]],
            ["Coeficiente", "380", c[380] + "%", "", ""],
            ["Porcentaje", "315", c[315].toFixed(2) + "%", "", ""],
            ["Coeficiente Calculado", "894", "", "", ""],
            ["Pagos a Cuenta en Exceso", "", "", "336", ""]
        ];

        rowsRenta.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.8);
            cell(148, y, 13, 5, r[1], 5, true, "center");
            cell(161, y, 69, 5, r[2] ? String(r[2]) : "", 6.8, true, "right");
            cell(230, y, 13, 5, r[3], 5, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        text("Reporte auxiliar académico. No sustituye la declaración oficial presentada ante SUNAT.", 8, 198, 5);
    }

    function pageTwo() {
        header(2);

        text("DETERMINACIÓN DE LA DEUDA", 8, 62, 7.3, true);

        titleCell(110, 58, 172, 6, "DETERMINACIÓN DE LA DEUDA");
        titleCell(110, 64, 57, 6, "IGV");
        titleCell(167, 64, 57, 6, "IVAP");
        titleCell(224, 64, 58, 6, "RENTA");

        let y = 70;
        const rows = [
            ["Impuesto Resultante o Saldo a Favor", "140", c[140], "353", "", "302", c[302]],
            ["Saldo a Favor del Periodo anterior", "145", c[145], "351", "", "303", c[303]],
            ["Tributo a Pagar o Saldo a Favor", "184", c[184], "352", "", "304", c[304]],
            ["Percepciones declaradas en el período", "171", c[171], "", "", "", ""],
            ["Saldo de percepciones anteriores", "168", c[168], "", "", "", ""],
            ["Saldo de percepciones no aplicadas", "164", c[164], "", "", "", ""],
            ["Retenciones declaradas en el periodo", "179", c[179], "", "", "", ""],
            ["Saldo de retenciones anteriores", "176", c[176], "", "", "", ""],
            ["Saldo de Retenciones no aplicadas", "165", c[165], "", "", "", ""],
            ["Retenciones tercera periodo", "", "", "", "", "326", c[326]],
            ["Retenciones tercera anteriores", "", "", "", "", "327", c[327]],
            ["Compensación Saldo Exportador", "", "", "347", "", "305", c[305]],
            ["ITAN", "", "", "", "", "328", c[328]],
            ["Sub Total", "681", c[681], "683", "", "682", c[682]],
            ["Pagos previos", "185", c[185], "342", "", "317", c[317]],
            ["Interés moratorio", "187", c[187], "343", "", "319", c[319]],
            ["Total deuda tributaria", "188", c[188], "344", "", "324", c[324]]
        ];

        rows.forEach(r => {
            cell(8, y, 102, 6, r[0], 5.2);
            cell(110, y, 12, 6, r[1], 5.2, true, "center");
            valueCell(122, y, 45, 6, r[2]);
            cell(167, y, 12, 6, r[3], 5.2, true, "center");
            valueCell(179, y, 45, 6, r[4]);
            cell(224, y, 12, 6, r[5], 5.2, true, "center");
            valueCell(236, y, 46, 6, r[6]);
            y += 6;
        });

        text("Resumen auxiliar generado automáticamente desde la liquidación integral.", 8, 185, 5);
        text("Este documento no reemplaza la declaración oficial ante SUNAT.", 8, 191, 5);
    }

    pageOne();
    doc.addPage("a4", "l");
    pageTwo();

    doc.save("PDT_0621_formato_auxiliar.pdf");
}

function limpiar() {
    document.querySelectorAll("input").forEach(i => {
        if (i.type === "number") {
            i.value = 0;
        }
    });

    document.getElementById("resultado").innerText = "Presione “Calcular liquidación” para generar el resumen.";
    document.getElementById("resultadoMulta").innerText = "La multa se calculará junto con la liquidación.";
    document.getElementById("tablaLiquidacion").innerText = "El cuadro se generará después del cálculo.";
    document.getElementById("tablaResumen").innerText = "El resumen se generará después del cálculo.";
    document.getElementById("tablaMeses").innerText = "Todavía no se agregaron meses al consolidado.";
    document.getElementById("contingencias").innerText = "Las contingencias aparecerán después del cálculo.";
    ultimoCalculo = null;
    ultimaMulta = null;
    mesesConsolidados = [];
}
</script>

</body>
</html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}
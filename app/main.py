from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Simulador de Liquidación Integral",
    description="Aplicación web para liquidación integral de IGV, renta, percepciones, retenciones, detracciones, ITAN, PDT 0621 auxiliar y contingencias.",
    version="2.0.0"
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

        .verde-suave {
            background: var(--verde-suave);
        }

        .lila-suave {
            background: var(--lila-suave);
        }

        .crema {
            background: var(--crema);
        }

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

        button:hover {
            background: var(--azul-oscuro);
        }

        .boton-verde {
            background: var(--verde);
        }

        .boton-naranja {
            background: var(--naranja);
        }

        .boton-rojo {
            background: var(--rojo);
        }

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
            button {
                display: none;
            }

            body {
                background: white;
            }

            .tarjeta {
                box-shadow: none;
                border: 1px solid #ccc;
            }
        }

        @media (max-width: 650px) {
            header {
                padding: 28px 24px;
            }

            header h1 {
                font-size: 27px;
            }

            .contenedor {
                padding: 12px;
            }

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
    <p>Capítulo XII | Auditoría tributaria mensual de IGV, Renta, percepciones, retenciones, detracciones, ITAN, PDT 0621 auxiliar y saldos a favor.</p>
</header>

<div class="contenedor">

    <div class="tarjeta">
        <h2>Datos brutos del periodo tributario</h2>
        <p>
            Ingrese los importes del periodo. El sistema calculará la liquidación integral,
            determinará el saldo a pagar o saldo a favor, generará un mapa de contingencias,
            un Excel profesional con fórmulas y un PDF auxiliar con formato similar al PDT 0621.
        </p>

        <div class="bloque crema">
            <h3>Datos del contribuyente para reporte auxiliar PDT 0621</h3>

            <div class="grid">
                <div>
                    <label>RUC</label>
                    <input id="ruc_contribuyente" value="20601234567">
                </div>

                <div>
                    <label>Razón social</label>
                    <input id="razon_social_contribuyente" value="EMPRESA PROVEEDORA DEL NORTE S.A.C.">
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
                <input id="periodo" value="ENERO 2026">

                <label>Ventas gravadas</label>
                <input id="ventas_gravadas" type="number" value="20000">

                <label>Ventas no gravadas</label>
                <input id="ventas_no_gravadas" type="number" value="10000">

                <label>Compras gravadas</label>
                <input id="compras_gravadas" type="number" value="12000">

                <label>Tasa IGV total (%)</label>
                <input id="tasa_igv" type="number" step="0.01" value="18">
            </div>

            <div class="bloque lila-suave">
                <h3>2. Saldos, retenciones, percepciones y detracciones</h3>

                <label>Saldo a favor del IGV del periodo anterior</label>
                <input id="saldo_favor_igv_anterior" type="number" value="1520">

                <label>Percepciones declaradas en el periodo</label>
                <input id="percepciones_periodo" type="number" value="64">

                <label>Saldo de percepciones de periodos anteriores</label>
                <input id="percepciones_anteriores" type="number" value="0">

                <label>Retenciones declaradas en el periodo</label>
                <input id="retenciones_periodo" type="number" value="0">

                <label>Saldo de retenciones de periodos anteriores</label>
                <input id="retenciones_anteriores" type="number" value="0">

                <label>Detracciones aplicadas como pago</label>
                <input id="detracciones_aplicadas" type="number" value="0">
            </div>

            <div class="bloque crema">
                <h3>3. Renta, ITAN y otros pagos</h3>

                <label>Régimen tributario</label>
                <select id="regimen" onchange="actualizarRentaPorRegimen()">
                    <option value="manual">Manual</option>
                    <option value="general">Régimen General</option>
                    <option value="mype">Régimen MYPE Tributario</option>
                    <option value="especial">Régimen Especial de Renta</option>
                    <option value="rus">Nuevo RUS / No aplica renta empresarial</option>
                </select>

                <label>Base renta automática</label>
                <input id="base_renta_auto" type="number" value="30000" readonly>

                <label>Ajuste a la base de renta</label>
                <input id="ajuste_base_renta" type="number" value="0">

                <label>Tasa de renta mensual (%)</label>
                <input id="tasa_renta" type="number" step="0.01" value="1">

                <label>Coeficiente de renta, si aplica (%)</label>
                <input id="coeficiente_renta" type="number" step="0.01" value="1.5">

                <label>Saldo a favor de renta anterior</label>
                <input id="saldo_favor_renta_anterior" type="number" value="0">

                <label>ITAN aplicado contra renta</label>
                <input id="itan_aplicado" type="number" value="0">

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
        <h2>Cuadros auxiliares: detracciones, percepciones y retenciones</h2>

        <p>
            Estos cuadros permiten simular operaciones sujetas al SPOT, percepciones y retenciones.
            Las tasas son editables porque dependen del tipo de operación, actividad económica, régimen aplicable
            y condición del contribuyente.
        </p>

        <div class="grid">
            <div class="bloque verde-suave">
                <h3>Detracción / SPOT</h3>

                <label>Tipo de operación o servicio</label>
                <select id="tipo_spot">
                    <option value="general">Operación sujeta a SPOT - General</option>
                    <option value="transporte">Servicio de transporte de bienes</option>
                    <option value="otros_servicios">Otros servicios empresariales</option>
                    <option value="no_sujeto">No sujeto a SPOT</option>
                </select>

                <label>Valor venta</label>
                <input id="spot_valor_venta" type="number" value="4813.56">

                <label>Tasa IGV (%)</label>
                <input id="spot_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa detracción (%)</label>
                <input id="spot_tasa" type="number" step="0.01" value="4">

                <label>Cuenta Banco de la Nación</label>
                <input id="spot_cuenta" value="CTA. CTE. BANCO DE LA NACIÓN">
            </div>

            <div class="bloque lila-suave">
                <h3>Percepción</h3>

                <label>Comprobante</label>
                <input id="percepcion_comprobante" value="F001-15">

                <label>Valor venta</label>
                <input id="percepcion_valor_venta" type="number" value="2724.58">

                <label>Tasa IGV (%)</label>
                <input id="percepcion_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa percepción (%)</label>
                <input id="percepcion_tasa" type="number" step="0.01" value="2">
            </div>

            <div class="bloque crema">
                <h3>Retención</h3>

                <label>Comprobante</label>
                <input id="retencion_comprobante" value="F001-512">

                <label>Valor venta</label>
                <input id="retencion_valor_venta" type="number" value="5762.71">

                <label>Tasa IGV (%)</label>
                <input id="retencion_tasa_igv" type="number" step="0.01" value="18">

                <label>Tasa retención (%)</label>
                <input id="retencion_tasa" type="number" step="0.01" value="3">
            </div>
        </div>

        <div class="nota">
            Nota técnica: la detracción se considera fondo aplicado al pago tributario; la percepción incrementa el importe pagado al proveedor y puede aplicarse contra el IGV; la retención reduce el importe cobrado por el proveedor y debe sustentarse con el comprobante de retención correspondiente.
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
            El simulador permite utilizar tasas variables. La tasa del IGV, la tasa del pago a cuenta de renta,
            el coeficiente, los saldos a favor, retenciones, percepciones, detracciones e ITAN son editables.
            Las detracciones se consideran como fondos aplicados al pago de la deuda, no como crédito fiscal.
            El Excel profesional descarga importes en formato numérico, con fórmulas visibles y hojas separadas.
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
let mesesConsolidados = [];

function numero(id) {
    const elemento = document.getElementById(id);
    if (!elemento) return 0;
    const valor = parseFloat(elemento.value);
    return isNaN(valor) ? 0 : valor;
}

function formato(n) {
    return Number(n || 0).toLocaleString("es-PE", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

function actualizarBaseRentaAutomatica() {
    const ventasGravadas = numero("ventas_gravadas");
    const ventasNoGravadas = numero("ventas_no_gravadas");
    const ajuste = numero("ajuste_base_renta");
    document.getElementById("base_renta_auto").value = (ventasGravadas + ventasNoGravadas + ajuste).toFixed(2);
}

function actualizarRentaPorRegimen() {
    const regimen = document.getElementById("regimen").value;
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

function calcular() {
    actualizarBaseRentaAutomatica();

    const periodo = document.getElementById("periodo").value;

    const ventasGravadas = numero("ventas_gravadas");
    const ventasNoGravadas = numero("ventas_no_gravadas");
    const comprasGravadas = numero("compras_gravadas");
    const tasaIgv = numero("tasa_igv") / 100;

    const saldoFavorIgvAnterior = numero("saldo_favor_igv_anterior");
    const percepcionesPeriodo = numero("percepciones_periodo");
    const percepcionesAnteriores = numero("percepciones_anteriores");
    const retencionesPeriodo = numero("retenciones_periodo");
    const retencionesAnteriores = numero("retenciones_anteriores");
    const detraccionesAplicadas = numero("detracciones_aplicadas");

    const regimen = document.getElementById("regimen").value;
    const baseRenta = numero("base_renta_auto");
    const tasaRentaManual = numero("tasa_renta") / 100;
    const coeficienteRenta = numero("coeficiente_renta") / 100;
    const saldoFavorRentaAnterior = numero("saldo_favor_renta_anterior");
    const itanAplicado = numero("itan_aplicado");
    const pagosPreviosRenta = numero("pagos_previos_renta");
    const interesMoratorio = numero("interes_moratorio");

    const igvVentas = ventasGravadas * tasaIgv;
    const totalVentasGravadas = ventasGravadas + igvVentas;

    const igvCompras = comprasGravadas * tasaIgv;
    const totalComprasGravadas = comprasGravadas + igvCompras;

    const impuestoResultanteIgv = igvVentas - igvCompras;

    const totalPercepciones = percepcionesPeriodo + percepcionesAnteriores;
    const totalRetenciones = retencionesPeriodo + retencionesAnteriores;

    const tributoIgvAntesDetracciones =
        impuestoResultanteIgv
        - saldoFavorIgvAnterior
        - totalPercepciones
        - totalRetenciones;

    let igvPorPagarAntesDetracciones = Math.max(tributoIgvAntesDetracciones, 0);
    let saldoFavorIgv = Math.max(tributoIgvAntesDetracciones * -1, 0);

    let detraccionAplicadaReal = Math.min(igvPorPagarAntesDetracciones, detraccionesAplicadas);
    let igvPorPagar = Math.max(igvPorPagarAntesDetracciones - detraccionAplicadaReal, 0);
    let saldoDetraccionesNoAplicado = Math.max(detraccionesAplicadas - detraccionAplicadaReal, 0);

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

    document.getElementById("resultado").innerText =
        "RESUMEN DE LIQUIDACIÓN - " + periodo + "\\n\\n" +
        "IGV de ventas: S/ " + formato(igvVentas) + "\\n" +
        "Crédito fiscal de compras: S/ " + formato(igvCompras) + "\\n" +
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
        "TOTAL DEUDA TRIBUTARIA: S/ " + formato(totalDeudaTributaria);

    generarTablaLiquidacion(ultimoCalculo);
    generarResumen(ultimoCalculo);
    generarContingencias(ultimoCalculo);
}

function generarTablaLiquidacion(d) {
    document.getElementById("tablaLiquidacion").innerHTML = `
        <table id="tablaExportar">
            <tr>
                <th>Concepto</th>
                <th>Base</th>
                <th>IGV / Tasa / Crédito</th>
                <th>Total / Resultado</th>
            </tr>

            <tr class="subtitulo">
                <td colspan="4">LIQUIDACIÓN DEL IGV</td>
            </tr>

            <tr>
                <td>Ventas gravadas</td>
                <td>S/ ${formato(d.ventasGravadas)}</td>
                <td>S/ ${formato(d.igvVentas)}</td>
                <td>S/ ${formato(d.totalVentasGravadas)}</td>
            </tr>

            <tr>
                <td>Ventas no gravadas</td>
                <td>S/ ${formato(d.ventasNoGravadas)}</td>
                <td>-</td>
                <td>S/ ${formato(d.ventasNoGravadas)}</td>
            </tr>

            <tr>
                <td>Compras gravadas</td>
                <td>S/ ${formato(d.comprasGravadas)}</td>
                <td>S/ ${formato(d.igvCompras)}</td>
                <td>S/ ${formato(d.totalComprasGravadas)}</td>
            </tr>

            <tr>
                <td><b>Impuesto resultante o saldo a favor</b></td>
                <td></td>
                <td><b>S/ ${formato(d.impuestoResultanteIgv)}</b></td>
                <td></td>
            </tr>

            <tr>
                <td>Saldo a favor periodo anterior</td>
                <td></td>
                <td>S/ ${formato(d.saldoFavorIgvAnterior)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Percepciones declaradas y anteriores</td>
                <td></td>
                <td>S/ ${formato(d.totalPercepciones)}</td>
                <td></td>
            </tr>

            <tr>
                <td>Retenciones declaradas y anteriores</td>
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
                <td><b>Saldo de IGV a favor para el siguiente periodo</b></td>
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
                <td>Saldo a favor de renta anterior</td>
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
                <td colspan="4">TOTAL DEUDA TRIBUTARIA</td>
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
        </table>
    `;
}

function generarResumen(d) {
    document.getElementById("tablaResumen").innerHTML = `
        <table>
            <tr>
                <th>Tributo</th>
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
                <td><b>TOTAL PAGO</b></td>
                <td class="positivo"><b>S/ ${formato(d.totalDeudaTributaria)}</b></td>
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

    if (d.regimen === "manual") {
        html += `<div class="alerta"><b>Advertencia:</b> La tasa de renta fue ingresada manualmente. Validar régimen tributario, coeficiente y porcentaje aplicable.</div>`;
    }

    if (d.itanAplicado > 0 && d.rentaPorPagar === 0) {
        html += `<div class="ok"><b>Control:</b> El ITAN aplicado cubrió total o parcialmente el pago a cuenta de renta.</div>`;
    }

    if (d.saldoDetraccionesNoAplicado > 0) {
        html += `<div class="ok"><b>Control:</b> Existe saldo de detracciones no aplicado por S/ ${formato(d.saldoDetraccionesNoAplicado)}. Puede mantenerse para pagos tributarios posteriores.</div>`;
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

    mesesConsolidados.push(JSON.parse(JSON.stringify(ultimoCalculo)));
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
                <th>IGV por pagar</th>
                <th>Saldo IGV</th>
                <th>Renta por pagar</th>
                <th>Total deuda</th>
            </tr>
    `;

    mesesConsolidados.forEach(m => {
        html += `
            <tr>
                <td>${m.periodo}</td>
                <td>S/ ${formato(m.igvPorPagar)}</td>
                <td>S/ ${formato(m.saldoFavorIgv)}</td>
                <td>S/ ${formato(m.rentaPorPagar)}</td>
                <td>S/ ${formato(m.totalDeudaTributaria)}</td>
            </tr>
        `;
    });

    html += `</table>`;
    document.getElementById("tablaMeses").innerHTML = html;
}

async function descargarExcelProfesional() {
    try {
        if (!window.ExcelJS) {
            alert("No se cargó la librería ExcelJS. Verifique su conexión a internet y vuelva a intentar.");
            return;
        }

        if (!ultimoCalculo && mesesConsolidados.length === 0) {
            alert("Primero debe calcular la liquidación.");
            return;
        }

        if (mesesConsolidados.length === 0 && ultimoCalculo) {
            mesesConsolidados.push(JSON.parse(JSON.stringify(ultimoCalculo)));
            renderizarMesesConsolidados();
        }

        const workbook = new ExcelJS.Workbook();
        workbook.creator = "Grupo 2 - Tributación I";
        workbook.created = new Date();
        workbook.calcProperties.fullCalcOnLoad = true;

        const formatoMoneda = '"S/ " #,##0.00';
        const formatoPorcentaje = '0.00%';

        const colorAzul = '1F4E79';
        const colorAzulSuave = 'EAF3F8';
        const colorVerdeSuave = 'EAF7F0';
        const colorLilaSuave = 'F3EFFB';
        const colorCrema = 'FFF8EC';
        const colorBlanco = 'FFFFFF';

        function bordeCompleto() {
            return {
                top: { style: 'thin', color: { argb: 'B7C9D6' } },
                left: { style: 'thin', color: { argb: 'B7C9D6' } },
                bottom: { style: 'thin', color: { argb: 'B7C9D6' } },
                right: { style: 'thin', color: { argb: 'B7C9D6' } }
            };
        }

        function titulo(ws, fila, desde, hasta, texto, color = colorAzul) {
            ws.mergeCells(fila, desde, fila, hasta);
            const celda = ws.getCell(fila, desde);
            celda.value = texto;
            celda.font = { bold: true, color: { argb: colorBlanco }, size: 13 };
            celda.alignment = { horizontal: 'center', vertical: 'middle' };
            celda.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: color } };
            celda.border = bordeCompleto();
            ws.getRow(fila).height = 24;
        }

        function cabecera(row) {
            row.eachCell(cell => {
                cell.font = { bold: true, color: { argb: colorBlanco } };
                cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: colorAzul } };
                cell.alignment = { horizontal: 'center', vertical: 'middle', wrapText: true };
                cell.border = bordeCompleto();
            });
        }

        function formatoTabla(ws) {
            ws.eachRow(row => {
                row.eachCell(cell => {
                    cell.border = bordeCompleto();
                    cell.alignment = { vertical: 'middle', wrapText: true };
                });
            });
        }

        function aplicarMoneda(ws, columnas, filaInicio = 1) {
            columnas.forEach(col => {
                for (let i = filaInicio; i <= ws.rowCount; i++) {
                    ws.getCell(i, col).numFmt = formatoMoneda;
                }
            });
        }

        function aplicarPorcentaje(ws, columnas, filaInicio = 1) {
            columnas.forEach(col => {
                for (let i = filaInicio; i <= ws.rowCount; i++) {
                    ws.getCell(i, col).numFmt = formatoPorcentaje;
                }
            });
        }

        const d = ultimoCalculo || mesesConsolidados[mesesConsolidados.length - 1];

        const ruc = document.getElementById("ruc_contribuyente")?.value || "";
        const razonSocial = document.getElementById("razon_social_contribuyente")?.value || "";
        const regimen = document.getElementById("regimen")?.value || "";

        const spotValorVenta = numero("spot_valor_venta");
        const spotTasaIgv = numero("spot_tasa_igv") / 100;
        const spotTasa = numero("spot_tasa") / 100;

        const percepcionVV = numero("percepcion_valor_venta");
        const percepcionTasaIgv = numero("percepcion_tasa_igv") / 100;
        const percepcionTasa = numero("percepcion_tasa") / 100;

        const retencionVV = numero("retencion_valor_venta");
        const retencionTasaIgv = numero("retencion_tasa_igv") / 100;
        const retencionTasa = numero("retencion_tasa") / 100;

        // ======================================================
        // HOJA 1: LIQUIDACIÓN MENSUAL
        // ======================================================

        const ws = workbook.addWorksheet('01_Liquidacion_Mensual');

        ws.columns = [
            { header: 'Concepto', width: 48 },
            { header: 'Base / Importe', width: 18 },
            { header: 'Tasa / Crédito', width: 18 },
            { header: 'Resultado', width: 18 },
            { header: 'Observación', width: 45 }
        ];

        titulo(ws, 1, 1, 5, 'SIMULADOR DE LIQUIDACIÓN INTEGRAL - IGV Y RENTA');

        ws.addRow([]);
        ws.addRow(['RUC', ruc, '', '', 'Dato del contribuyente']);
        ws.addRow(['Razón social', razonSocial, '', '', 'Dato del contribuyente']);
        ws.addRow(['Periodo', d.periodo, '', '', 'Periodo tributario']);
        ws.addRow(['Régimen tributario', regimen, '', '', 'Editable según contribuyente']);
        ws.addRow([]);

        const f = ws.rowCount + 1;

        ws.addRow(['Ventas gravadas', d.ventasGravadas, '', { formula: `B${f}*(1+$C$${f + 3})`, result: d.totalVentasGravadas }, 'Total con IGV']);
        ws.addRow(['Ventas no gravadas', d.ventasNoGravadas, '', d.ventasNoGravadas, 'No generan débito fiscal']);
        ws.addRow(['Compras gravadas', d.comprasGravadas, '', { formula: `B${f + 2}*(1+$C$${f + 3})`, result: d.totalComprasGravadas }, 'Total con IGV']);
        ws.addRow(['Tasa IGV', '', d.tasaIgv, '', 'Tasa editable']);
        ws.addRow(['IGV ventas', '', '', { formula: `B${f}*$C$${f + 3}`, result: d.igvVentas }, 'Débito fiscal']);
        ws.addRow(['Crédito fiscal compras', '', '', { formula: `B${f + 2}*$C$${f + 3}`, result: d.igvCompras }, 'Crédito fiscal']);
        ws.addRow(['Impuesto resultante IGV', '', '', { formula: `D${f + 4}-D${f + 5}`, result: d.impuestoResultanteIgv }, 'Débito menos crédito']);
        ws.addRow(['Saldo a favor anterior IGV', d.saldoFavorIgvAnterior, '', '', 'Saldo arrastrado']);
        ws.addRow(['Percepciones aplicadas', d.totalPercepciones, '', '', 'Periodo + anteriores']);
        ws.addRow(['Retenciones aplicadas', d.totalRetenciones, '', '', 'Periodo + anteriores']);
        ws.addRow(['Tributo IGV antes de detracciones', '', '', { formula: `D${f + 6}-B${f + 7}-B${f + 8}-B${f + 9}`, result: d.impuestoResultanteIgv - d.saldoFavorIgvAnterior - d.totalPercepciones - d.totalRetenciones }, 'Resultado previo']);
        ws.addRow(['Detracciones aplicadas', d.detraccionAplicadaReal, '', '', 'SPOT aplicado como pago']);
        ws.addRow(['IGV por pagar', '', '', { formula: `MAX(D${f + 10}-B${f + 11},0)`, result: d.igvPorPagar }, 'Si es positivo, se paga']);
        ws.addRow(['Saldo a favor IGV', '', '', { formula: `MAX((D${f + 10})*-1,0)`, result: d.saldoFavorIgv }, 'Saldo para periodo siguiente']);

        ws.addRow([]);
        const r = ws.rowCount + 1;

        ws.addRow(['Base renta automática', d.baseRenta, '', '', 'Ventas gravadas + no gravadas + ajustes']);
        ws.addRow(['Tasa renta mensual', '', d.tasaRentaAplicada, '', 'Variable según régimen']);
        ws.addRow(['Pago a cuenta renta', '', '', { formula: `B${r}*C${r + 1}`, result: d.rentaCalculada }, 'Base renta x tasa']);
        ws.addRow(['Saldo a favor renta anterior', d.saldoFavorRentaAnterior, '', '', 'Crédito anterior']);
        ws.addRow(['ITAN aplicado', d.itanAplicado, '', '', 'Crédito contra renta']);
        ws.addRow(['Pagos previos renta', d.pagosPreviosRenta, '', '', 'Pagos efectuados']);
        ws.addRow(['Renta por pagar', '', '', { formula: `MAX(D${r + 2}-B${r + 3}-B${r + 4}-B${r + 5},0)`, result: d.rentaPorPagar }, 'Pago mensual']);
        ws.addRow(['Saldo a favor renta', '', '', { formula: `MAX((D${r + 2}-B${r + 3}-B${r + 4}-B${r + 5})*-1,0)`, result: d.saldoFavorRenta }, 'Saldo posterior']);
        ws.addRow(['Interés moratorio / otros cargos', d.interesMoratorio, '', '', 'Si corresponde']);
        ws.addRow(['TOTAL DEUDA TRIBUTARIA', '', '', { formula: `D${f + 12}+D${r + 6}+B${r + 8}`, result: d.totalDeudaTributaria }, 'IGV + Renta + intereses']);

        formatoTabla(ws);
        aplicarMoneda(ws, [2, 4], 1);
        aplicarPorcentaje(ws, [3], 1);

        ws.eachRow(row => {
            if (String(row.getCell(1).value || '').includes('TOTAL')) {
                row.eachCell(cell => {
                    cell.font = { bold: true };
                    cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: colorCrema } };
                });
            }
        });

        // ======================================================
        // HOJA 2: CONSOLIDADO
        // ======================================================

        const wsCon = workbook.addWorksheet('02_Consolidado');

        wsCon.columns = [
            { header: 'Periodo', width: 18 },
            { header: 'Ventas gravadas', width: 18 },
            { header: 'Ventas no gravadas', width: 20 },
            { header: 'Compras gravadas', width: 18 },
            { header: 'IGV ventas', width: 18 },
            { header: 'Crédito fiscal', width: 18 },
            { header: 'IGV por pagar', width: 18 },
            { header: 'Saldo favor IGV', width: 18 },
            { header: 'Renta por pagar', width: 18 },
            { header: 'Total deuda', width: 18 }
        ];

        titulo(wsCon, 1, 1, 10, 'CONSOLIDADO DE LIQUIDACIÓN TRIBUTARIA');

        wsCon.addRow([]);

        mesesConsolidados.forEach(m => {
            wsCon.addRow([
                m.periodo,
                m.ventasGravadas,
                m.ventasNoGravadas,
                m.comprasGravadas,
                m.igvVentas,
                m.igvCompras,
                m.igvPorPagar,
                m.saldoFavorIgv,
                m.rentaPorPagar,
                m.totalDeudaTributaria
            ]);
        });

        const ultimaFila = wsCon.rowCount;

        wsCon.addRow([]);
        wsCon.addRow([
            'TOTAL',
            { formula: `SUM(B3:B${ultimaFila})` },
            { formula: `SUM(C3:C${ultimaFila})` },
            { formula: `SUM(D3:D${ultimaFila})` },
            { formula: `SUM(E3:E${ultimaFila})` },
            { formula: `SUM(F3:F${ultimaFila})` },
            { formula: `SUM(G3:G${ultimaFila})` },
            { formula: `SUM(H3:H${ultimaFila})` },
            { formula: `SUM(I3:I${ultimaFila})` },
            { formula: `SUM(J3:J${ultimaFila})` }
        ]);

        formatoTabla(wsCon);
        aplicarMoneda(wsCon, [2, 3, 4, 5, 6, 7, 8, 9, 10], 1);

        // ======================================================
        // HOJA 3: DETRACCIONES
        // ======================================================

        const wsSpot = workbook.addWorksheet('03_Detracciones_SPOT');

        wsSpot.columns = [
            { header: 'Tipo de operación', width: 35 },
            { header: 'Valor venta', width: 18 },
            { header: 'Tasa IGV', width: 14 },
            { header: 'IGV', width: 18 },
            { header: 'Total comprobante', width: 20 },
            { header: 'Tasa detracción', width: 18 },
            { header: 'Monto detracción', width: 20 },
            { header: 'Neto a pagar', width: 18 },
            { header: 'Cuenta Banco Nación', width: 35 },
            { header: 'Observación', width: 45 }
        ];

        titulo(wsSpot, 1, 1, 10, 'CUADRO AUXILIAR DE DETRACCIONES - SPOT');

        wsSpot.addRow([]);
        wsSpot.addRow([
            document.getElementById("tipo_spot")?.value || '',
            spotValorVenta,
            spotTasaIgv,
            { formula: 'B3*C3', result: spotValorVenta * spotTasaIgv },
            { formula: 'B3+D3', result: spotValorVenta + (spotValorVenta * spotTasaIgv) },
            spotTasa,
            { formula: 'E3*F3', result: (spotValorVenta + (spotValorVenta * spotTasaIgv)) * spotTasa },
            { formula: 'E3-G3', result: (spotValorVenta + (spotValorVenta * spotTasaIgv)) - ((spotValorVenta + (spotValorVenta * spotTasaIgv)) * spotTasa) },
            document.getElementById("spot_cuenta")?.value || '',
            'Tasa editable según tipo de operación'
        ]);

        formatoTabla(wsSpot);
        aplicarMoneda(wsSpot, [2, 4, 5, 7, 8], 1);
        aplicarPorcentaje(wsSpot, [3, 6], 1);

        // ======================================================
        // HOJA 4: PERCEPCIONES
        // ======================================================

        const wsPer = workbook.addWorksheet('04_Percepciones');

        wsPer.columns = [
            { header: 'Comprobante', width: 18 },
            { header: 'Valor venta', width: 18 },
            { header: 'Tasa IGV', width: 14 },
            { header: 'IGV', width: 18 },
            { header: 'Total comprobante', width: 20 },
            { header: 'Tasa percepción', width: 18 },
            { header: 'Monto percepción', width: 20 },
            { header: 'Total a pagar', width: 18 },
            { header: 'Observación', width: 45 }
        ];

        titulo(wsPer, 1, 1, 9, 'CUADRO AUXILIAR DE PERCEPCIONES');

        wsPer.addRow([]);
        wsPer.addRow([
            document.getElementById("percepcion_comprobante")?.value || '',
            percepcionVV,
            percepcionTasaIgv,
            { formula: 'B3*C3', result: percepcionVV * percepcionTasaIgv },
            { formula: 'B3+D3', result: percepcionVV + (percepcionVV * percepcionTasaIgv) },
            percepcionTasa,
            { formula: 'E3*F3', result: (percepcionVV + (percepcionVV * percepcionTasaIgv)) * percepcionTasa },
            { formula: 'E3+G3', result: (percepcionVV + (percepcionVV * percepcionTasaIgv)) + ((percepcionVV + (percepcionVV * percepcionTasaIgv)) * percepcionTasa) },
            'La percepción incrementa el total a pagar y puede aplicarse contra IGV.'
        ]);

        formatoTabla(wsPer);
        aplicarMoneda(wsPer, [2, 4, 5, 7, 8], 1);
        aplicarPorcentaje(wsPer, [3, 6], 1);

        // ======================================================
        // HOJA 5: RETENCIONES
        // ======================================================

        const wsRet = workbook.addWorksheet('05_Retenciones');

        wsRet.columns = [
            { header: 'Comprobante', width: 18 },
            { header: 'Valor venta', width: 18 },
            { header: 'Tasa IGV', width: 14 },
            { header: 'IGV', width: 18 },
            { header: 'Total comprobante', width: 20 },
            { header: 'Tasa retención', width: 18 },
            { header: 'Monto retención', width: 20 },
            { header: 'Neto cobrado', width: 18 },
            { header: 'Observación', width: 45 }
        ];

        titulo(wsRet, 1, 1, 9, 'CUADRO AUXILIAR DE RETENCIONES');

        wsRet.addRow([]);
        wsRet.addRow([
            document.getElementById("retencion_comprobante")?.value || '',
            retencionVV,
            retencionTasaIgv,
            { formula: 'B3*C3', result: retencionVV * retencionTasaIgv },
            { formula: 'B3+D3', result: retencionVV + (retencionVV * retencionTasaIgv) },
            retencionTasa,
            { formula: 'E3*F3', result: (retencionVV + (retencionVV * retencionTasaIgv)) * retencionTasa },
            { formula: 'E3-G3', result: (retencionVV + (retencionVV * retencionTasaIgv)) - ((retencionVV + (retencionVV * retencionTasaIgv)) * retencionTasa) },
            'La retención reduce el importe cobrado por el proveedor.'
        ]);

        formatoTabla(wsRet);
        aplicarMoneda(wsRet, [2, 4, 5, 7, 8], 1);
        aplicarPorcentaje(wsRet, [3, 6], 1);

        // ======================================================
        // HOJA 6: CONTINGENCIAS
        // ======================================================

        const wsCont = workbook.addWorksheet('06_Mapa_Contingencias');

        wsCont.columns = [
            { header: 'Área', width: 25 },
            { header: 'Riesgo / Control', width: 70 },
            { header: 'Nivel', width: 15 },
            { header: 'Recomendación', width: 70 }
        ];

        titulo(wsCont, 1, 1, 4, 'MAPA DE CONTINGENCIAS TRIBUTARIAS');

        const contingencias = [];

        if (d.comprasGravadas > d.ventasGravadas) {
            contingencias.push(['Crédito fiscal', 'Compras gravadas superan ventas gravadas.', 'Alto', 'Revisar causalidad, comprobantes, bancarización y destino de las adquisiciones.']);
        }

        if (d.saldoFavorIgv > 0) {
            contingencias.push(['IGV', 'Existe saldo a favor de IGV para el periodo siguiente.', 'Medio', 'Verificar correcto arrastre y consistencia con declaración mensual.']);
        }

        if (d.totalPercepciones > 0) {
            contingencias.push(['Percepciones', 'Se aplicaron percepciones en la liquidación.', 'Medio', 'Verificar constancias, periodo de aplicación y saldo no aplicado.']);
        }

        if (d.totalRetenciones > 0) {
            contingencias.push(['Retenciones', 'Se aplicaron retenciones en la liquidación.', 'Medio', 'Conciliar facturas con comprobantes de retención.']);
        }

        if (d.detraccionAplicadaReal > 0) {
            contingencias.push(['SPOT', 'Se aplicaron detracciones como pago.', 'Medio', 'Verificar constancias de depósito y cuenta del Banco de la Nación.']);
        }

        if (d.itanAplicado > 0) {
            contingencias.push(['ITAN', 'Se aplicó ITAN contra renta mensual.', 'Medio', 'Validar que el ITAN esté efectivamente pagado y sea aplicable contra pagos a cuenta.']);
        }

        if (contingencias.length === 0) {
            contingencias.push(['General', 'No se identificaron contingencias críticas con los datos ingresados.', 'Bajo', 'Mantener sustento documentario y conciliaciones mensuales.']);
        }

        contingencias.forEach(r => wsCont.addRow(r));
        formatoTabla(wsCont);

        // ======================================================
        // HOJA 7: AUXILIAR PDT 0621
        // ======================================================

        const wsPdt = workbook.addWorksheet('07_Auxiliar_PDT_0621');

        wsPdt.columns = [
            { header: 'Sección', width: 35 },
            { header: 'Casilla', width: 12 },
            { header: 'Concepto', width: 55 },
            { header: 'Importe', width: 18 },
            { header: 'Observación', width: 50 }
        ];

        titulo(wsPdt, 1, 1, 5, 'AUXILIAR PDT 0621 - IGV RENTA MENSUAL');

        wsPdt.addRow([]);

        const pdtRows = [
            ['IGV Ventas', 100, 'Ventas netas gravadas', d.ventasGravadas, 'Base imponible'],
            ['IGV Ventas', 101, 'IGV de ventas', d.igvVentas, 'Débito fiscal'],
            ['IGV Ventas', 105, 'Ventas no gravadas', d.ventasNoGravadas, 'Informativo'],
            ['IGV Compras', 107, 'Compras netas gravadas', d.comprasGravadas, 'Base crédito fiscal'],
            ['IGV Compras', 108, 'IGV compras', d.igvCompras, 'Crédito fiscal'],
            ['Determinación IGV', 140, 'Impuesto resultante o saldo a favor', d.impuestoResultanteIgv, 'IGV ventas - crédito'],
            ['Determinación IGV', 145, 'Saldo a favor periodo anterior', d.saldoFavorIgvAnterior, 'Saldo arrastrado'],
            ['Determinación IGV', 171, 'Percepciones declaradas en el periodo', d.percepcionesPeriodo, 'Aplicación mensual'],
            ['Determinación IGV', 179, 'Retenciones declaradas en el periodo', d.retencionesPeriodo, 'Aplicación mensual'],
            ['Determinación IGV', 681, 'Sub total IGV', d.igvPorPagar, 'Antes de pagos previos'],
            ['Determinación IGV', 185, 'Pagos previos / detracciones', d.detraccionAplicadaReal, 'SPOT aplicado'],
            ['Determinación IGV', 188, 'Total deuda tributaria IGV', d.igvPorPagar, 'IGV por pagar'],
            ['Renta', 301, 'Ingresos netos', d.baseRenta, 'Base pago a cuenta'],
            ['Renta', 312, 'Pago a cuenta calculado', d.rentaCalculada, 'Base x tasa'],
            ['Renta', 328, 'ITAN aplicado', d.itanAplicado, 'Crédito contra renta'],
            ['Renta', 682, 'Sub total renta', d.rentaPorPagar, 'Después de créditos'],
            ['Renta', 317, 'Pagos previos renta', d.pagosPreviosRenta, 'Pagos efectuados'],
            ['Renta', 324, 'Total deuda tributaria renta', d.rentaPorPagar + d.interesMoratorio, 'Renta + intereses']
        ];

        pdtRows.forEach(r => wsPdt.addRow(r));
        formatoTabla(wsPdt);
        aplicarMoneda(wsPdt, [4], 1);

        workbook.eachSheet((worksheet) => {
            worksheet.views = [{ state: 'frozen', ySplit: 1 }];
            if (worksheet.rowCount >= 1) {
                worksheet.getRow(1).height = 24;
            }
        });

        const buffer = await workbook.xlsx.writeBuffer();

        const blob = new Blob([buffer], {
            type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        });

        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");

        a.href = url;
        a.download = "liquidacion_integral_profesional.xlsx";
        document.body.appendChild(a);
        a.click();
        a.remove();

        URL.revokeObjectURL(url);

    } catch (error) {
        console.error(error);
        alert("Error al generar el Excel profesional: " + error.message);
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

    const ruc = document.getElementById("ruc_contribuyente")?.value || "";
    const razonSocial = document.getElementById("razon_social_contribuyente")?.value || "";
    const numeroOrden = document.getElementById("numero_orden")?.value || "";
    const tipoDeclaracion = document.getElementById("tipo_declaracion")?.value || "Original";
    const fechaPresentacion = document.getElementById("fecha_presentacion")?.value || "";
    const tipoMoneda = document.getElementById("tipo_moneda")?.value || "Soles";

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

    function cell(x, y, w, h, txt = "", size = 5.5, bold = false, align = "left") {
        box(x, y, w, h);
        if (txt !== "") {
            let tx = x + 1.5;
            if (align === "center") tx = x + w / 2;
            if (align === "right") tx = x + w - 1.5;
            text(txt, tx, y + h - 1.8, size, bold, align);
        }
    }

    function valueCell(x, y, w, h, value) {
        cell(x, y, w, h, money(value), 5.5, false, "right");
    }

    function titleCell(x, y, w, h, txt) {
        doc.setFont("helvetica", "bold");
        doc.setFontSize(5.3);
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

        cell(52, 28, 35, 6, "Número de Orden", 5.3, true);
        cell(87, 28, 120, 6, numeroOrden, 5.1);
        cell(207, 28, 25, 6, "Fecha de Presentación", 5.3, true, "center");
        cell(232, 28, 10, 6, fechaPresentacion, 5.1, false, "center");

        cell(52, 34, 35, 6, "Tipo de Declaración", 5.3, true);
        cell(87, 34, 120, 6, tipoDeclaracion, 5.1);
        cell(207, 34, 25, 6, "Tipo de Moneda", 5.3, true, "center");
        cell(232, 34, 10, 6, tipoMoneda, 5.1, false, "center");
    }

    function pageOne() {
        header(1);

        text("IGV VENTAS", 8, 54, 6.5, true);

        titleCell(178, 53, 104, 6, "IGV CUENTA PROPIA");
        titleCell(178, 59, 52, 5, "BASE");
        titleCell(230, 59, 52, 5, "TRIBUTO");

        let y = 64;
        const rowsVentas = [
            ["Ventas Netas", "100", c[100], "101", c[101]],
            ["Ventas Netas Gravadas Ley N° 31556 y modificatorias", "154", "", "155", ""],
            ["Descuentos Concedidos y/o devoluciones de Ventas", "102", "", "103", ""],
            ["Ventas de bienes (ley 27037 inc. 11.1, 12.1, 12.3 y 12.4)", "160", "", "161", ""],
            ["Descuentos y devoluciones (ley 27037)", "162", "", "163", ""],
            ["Exportaciones Facturadas en el periodo", "106", "", "", ""],
            ["Exportaciones Embarcadas en el periodo", "127", "", "", ""],
            ["Ventas no Gravadas (Sin Considerar exportaciones)", "105", c[105], "", ""],
            ["Ventas no Gravadas (Sin efecto en ratio)", "109", "", "", ""],
            ["Otras ventas (inciso ii), numeral 6.2 - art. 6 del Reglamento", "112", "", "", ""]
        ];

        rowsVentas.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.7);
            cell(148, y, 13, 5, r[1], 4.7, true, "center");
            valueCell(161, y, 69, 5, r[2]);
            cell(230, y, 13, 5, r[3], 4.7, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        cell(8, y, 222, 5, "Total", 4.7);
        cell(230, y, 13, 5, "131", 4.7, true, "center");
        valueCell(243, y, 39, 5, c[131]);

        y += 13;
        text("IGV COMPRAS", 8, y, 6.5, true);
        y += 6;

        titleCell(178, y - 1, 104, 6, "IGV CUENTA PROPIA");
        titleCell(178, y + 5, 52, 5, "BASE");
        titleCell(230, y + 5, 52, 5, "TRIBUTO");
        y += 10;

        const rowsCompras = [
            ["Compras netas destinadas a ventas gravadas exclusivamente", "107", c[107], "108", c[108]],
            ["Compras Netas destinadas a Vtas Gravadas Ley N° 31556 y modificatorias", "156", "", "157", ""],
            ["Compras netas destinada a ventas gravadas y no gravadas", "110", "", "111", ""],
            ["Compras netas destinada a ventas no gravadas exclusivamente", "113", "", "", ""],
            ["Compras netas destinadas a ventas gravadas exclusivamente", "114", "", "115", ""],
            ["Compras netas destinada a ventas gravadas y no gravadas", "116", "", "117", ""],
            ["Compras netas destinada a ventas no gravadas exclusivamente", "119", "", "", ""],
            ["Compras internas no gravadas", "120", "", "", ""],
            ["Compras importadas no gravadas", "122", "", "", ""]
        ];

        rowsCompras.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.6);
            cell(148, y, 13, 5, r[1], 4.7, true, "center");
            valueCell(161, y, 69, 5, r[2]);
            cell(230, y, 13, 5, r[3], 4.7, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        cell(8, y, 222, 5, "TOTAL", 4.7);
        cell(230, y, 13, 5, "178", 4.7, true, "center");
        valueCell(243, y, 39, 5, c[178]);
        y += 5;
        cell(8, y, 222, 5, "CRÉDITO FISCAL ESPECIAL", 4.7);
        cell(230, y, 13, 5, "172", 4.7, true, "center");
        valueCell(243, y, 39, 5, "");
        y += 5;
        cell(8, y, 140, 5, "COEFICIENTE", 4.7);
        cell(148, y, 13, 5, "173", 4.7, true, "center");
        cell(161, y, 69, 5, "", 4.7);

        y += 15;
        text("IVAP", 8, y, 6.5, true);
        y += 6;

        titleCell(178, y - 1, 104, 6, "IVAP");
        titleCell(178, y + 5, 52, 5, "BASE");
        titleCell(230, y + 5, 52, 5, "TRIBUTO");
        y += 10;

        cell(8, y, 140, 5, "Ventas Gravadas", 4.7);
        cell(148, y, 13, 5, "340", 4.7, true, "center");
        cell(161, y, 69, 5, "", 4.7);
        cell(230, y, 13, 5, "341", 4.7, true, "center");
        cell(243, y, 39, 5, "", 4.7);
        y += 5;

        cell(8, y, 222, 5, "Otros Créditos IVAP", 4.7);
        cell(230, y, 13, 5, "182", 4.7, true, "center");
        cell(243, y, 39, 5, "", 4.7);

        y += 15;
        text("RENTA", 8, y, 6.5, true);
        y += 6;

        titleCell(178, y - 1, 104, 6, "RENTA");
        titleCell(178, y + 5, 52, 5, "BASE");
        titleCell(230, y + 5, 52, 5, "TRIBUTO");
        y += 10;

        const rowsRenta = [
            ["Ingresos Netos", "301", c[301], "312", c[312]],
            ["Coeficiente", "380", c[380] + "%", "", ""],
            ["Porcentaje", "315", c[315] + "%", "", ""],
            ["Coeficiente Calculado (aplicado para el Cálculo de la Cas312)", "894", "", "", ""],
            ["Pagos a Cuenta en Exceso del Presente Ejercicio", "", "", "336", ""]
        ];

        rowsRenta.forEach(r => {
            cell(8, y, 140, 5, r[0], 4.7);
            cell(148, y, 13, 5, r[1], 4.7, true, "center");
            cell(161, y, 69, 5, r[2] ? String(r[2]) : "", 4.7, false, "right");
            cell(230, y, 13, 5, r[3], 4.7, true, "center");
            valueCell(243, y, 39, 5, r[4]);
            y += 5;
        });

        text("Reporte auxiliar académico. No sustituye la declaración oficial presentada ante SUNAT.", 8, 198, 5);
    }

    function pageTwo() {
        header(2);

        text("DETERMINACIÓN DE LA DEUDA", 8, 62, 7, true);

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
            ["Saldo de percepciones de periodos anteriores", "168", c[168], "", "", "", ""],
            ["Saldo de percepciones no aplicadas", "164", c[164], "", "", "", ""],
            ["Retenciones declaradas en el periodo", "179", c[179], "", "", "", ""],
            ["Saldo de retenciones de periodos anteriores", "176", c[176], "", "", "", ""],
            ["Saldo de Retenciones no aplicadas", "165", c[165], "", "", "", ""],
            ["Retenciones de tercera declaradas en periodo", "", "", "", "", "326", c[326]],
            ["Retenciones de tercera declaradas en periodos anteriores", "", "", "", "", "327", c[327]],
            ["Compensación Saldo a Favor del Exportador", "", "", "347", "", "305", c[305]],
            ["Impuesto Temporal a los Activos Netos", "", "", "", "", "328", c[328]],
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
    document.getElementById("tablaLiquidacion").innerText = "El cuadro se generará después del cálculo.";
    document.getElementById("tablaResumen").innerText = "El resumen se generará después del cálculo.";
    document.getElementById("tablaMeses").innerText = "Todavía no se agregaron meses al consolidado.";
    document.getElementById("contingencias").innerText = "Las contingencias aparecerán después del cálculo.";
    ultimoCalculo = null;
    mesesConsolidados = [];
}
</script>

</body>
</html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}
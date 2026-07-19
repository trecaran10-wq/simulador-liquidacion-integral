from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Simulador de Liquidación Integral",
    description="Aplicación web para liquidación integral de IGV, renta, percepciones, retenciones, detracciones, ITAN y contingencias.",
    version="1.0.0"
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
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf-autotable/3.8.2/jspdf.plugin.autotable.min.js"></script>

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
            max-width: 1250px;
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
    <p>Capítulo XII | Auditoría tributaria mensual de IGV, Renta, percepciones, retenciones, detracciones, ITAN y saldos a favor.</p>
</header>

<div class="contenedor">

    <div class="tarjeta">
        <h2>Datos brutos del periodo tributario</h2>
        <p>
            Ingrese los importes del periodo. El sistema calculará la liquidación integral,
            determinará el saldo a pagar o saldo a favor y generará un mapa de contingencias.
        </p>
        <div class="bloque crema">
    <h3>Datos del contribuyente para reporte PDT 0621</h3>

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

                <label>Base para pago a cuenta de renta</label>
                <input id="base_renta" type="number" value="30000">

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
        <button onclick="descargarExcel()">Descargar cuadro en Excel</button>
        <button onclick="generarPDT0621PDF()">Generar PDF PDT 0621</button>
        <button class="boton-naranja" onclick="window.print()">Imprimir / guardar PDF</button>
        <button onclick="limpiar()">Limpiar</button>

        <div id="resultado" class="resultado">
            Presione “Calcular liquidación” para generar el resumen.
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

function numero(id) {
    const valor = parseFloat(document.getElementById(id).value);
    return isNaN(valor) ? 0 : valor;
}

function formato(n) {
    return n.toLocaleString("es-PE", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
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
    const baseRenta = numero("base_renta");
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
        igvVentas,
        igvCompras,
        totalVentasGravadas,
        totalComprasGravadas,
        impuestoResultanteIgv,
        saldoFavorIgvAnterior,
        totalPercepciones,
        totalRetenciones,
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
                <td>Base de renta</td>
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
        html += `<div class="ok"><b>Control:</b> Existen percepciones aplicadas. Verificar constancias y declaración del agente.</div>`;
    }

    if (d.totalRetenciones > 0) {
        html += `<div class="ok"><b>Control:</b> Existen retenciones aplicadas. Verificar comprobantes de retención y cruce con facturas.</div>`;
    }

    if (d.detraccionesAplicadas > 0) {
        html += `<div class="ok"><b>Control:</b> Se aplicaron detracciones como pago. Verificar constancias de depósito y disponibilidad en cuenta de detracciones.</div>`;
    }

    if (d.igvPorPagar > 0 && d.detraccionesAplicadas === 0) {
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

function descargarExcel() {
    if (!ultimoCalculo) {
        alert("Primero debe calcular la liquidación.");
        return;
    }

    const tabla1 = document.getElementById("tablaLiquidacion").innerHTML;
    const tabla2 = document.getElementById("tablaResumen").innerHTML;
    const contingencias = document.getElementById("contingencias").innerHTML;

    const contenido = `
        <html>
        <head>
            <meta charset="UTF-8">
        </head>
        <body>
            <h2>Simulador de Liquidación Integral</h2>
            <h3>Periodo: ${ultimoCalculo.periodo}</h3>
            ${tabla1}
            <br>
            <h3>Resumen</h3>
            ${tabla2}
            <br>
            <h3>Mapa de contingencias</h3>
            ${contingencias}
        </body>
        </html>
    `;

    const blob = new Blob([contenido], {
        type: "application/vnd.ms-excel;charset=utf-8;"
    });

    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");

    a.href = url;
    a.download = "liquidacion_integral_tributaria.xls";
    document.body.appendChild(a);
    a.click();
    a.remove();
}
function generarPDT0621PDF() {
    if (!ultimoCalculo) {
        alert("Primero debe calcular la liquidación.");
        return;
    }

    const { jsPDF } = window.jspdf;
    const doc = new jsPDF("p", "mm", "a4");

    const d = ultimoCalculo;

    const ruc = document.getElementById("ruc_contribuyente").value || "";
    const razonSocial = document.getElementById("razon_social_contribuyente").value || "";
    const numeroOrden = document.getElementById("numero_orden").value || "";
    const tipoDeclaracion = document.getElementById("tipo_declaracion").value || "Original";
    const fechaPresentacion = document.getElementById("fecha_presentacion").value || "";
    const tipoMoneda = document.getElementById("tipo_moneda").value || "Soles";

    const percepcionesPeriodo = numero("percepciones_periodo");
    const percepcionesAnteriores = numero("percepciones_anteriores");
    const retencionesPeriodo = numero("retenciones_periodo");
    const retencionesAnteriores = numero("retenciones_anteriores");
    const coeficienteRenta = numero("coeficiente_renta");

    const casilla100 = d.ventasGravadas;
    const casilla101 = d.igvVentas;
    const casilla105 = d.ventasNoGravadas;

    const casilla107 = d.comprasGravadas;
    const casilla108 = d.igvCompras;

    const casilla140 = d.impuestoResultanteIgv;
    const casilla145 = d.saldoFavorIgvAnterior;
    const casilla184 = d.impuestoResultanteIgv - d.saldoFavorIgvAnterior;

    const casilla171 = percepcionesPeriodo;
    const casilla168 = percepcionesAnteriores;
    const casilla164 = Math.max((percepcionesPeriodo + percepcionesAnteriores) - Math.max(casilla184, 0), 0);

    const casilla179 = retencionesPeriodo;
    const casilla176 = retencionesAnteriores;
    const casilla165 = d.saldoFavorIgv;

    const casilla681 = d.igvPorPagar;
    const casilla185 = d.detraccionAplicadaReal;
    const casilla187 = 0;
    const casilla188 = d.igvPorPagar;

    const casilla301 = d.baseRenta;
    const casilla312 = d.rentaCalculada;
    const casilla380 = coeficienteRenta;
    const casilla315 = d.tasaRentaAplicada * 100;

    const casilla302 = d.rentaCalculada;
    const casilla303 = d.saldoFavorRentaAnterior;
    const casilla304 = d.rentaCalculada - d.saldoFavorRentaAnterior;

    const casilla326 = 0;
    const casilla327 = 0;
    const casilla347 = 0;
    const casilla328 = d.itanAplicado;
    const casilla682 = d.rentaPorPagar;
    const casilla317 = d.pagosPreviosRenta;
    const casilla319 = d.interesMoratorio;
    const casilla324 = d.rentaPorPagar + d.interesMoratorio;

    function monedaPDF(n) {
        return "S/ " + Number(n || 0).toLocaleString("es-PE", {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        });
    }

    function encabezado(pagina) {
        doc.setFillColor(31, 78, 121);
        doc.rect(10, 10, 190, 18, "F");

        doc.setTextColor(255, 255, 255);
        doc.setFontSize(12);
        doc.setFont(undefined, "bold");
        doc.text("SUNAT - DECLARACIÓN PAGO 0621", 14, 18);
        doc.text("PDT IGV - RENTA MENSUAL", 105, 18);

        doc.setFontSize(8);
        doc.text("Reporte auxiliar generado por simulador académico", 14, 25);
        doc.text("Pág. " + pagina, 185, 25);

        doc.setTextColor(0, 0, 0);
    }

    encabezado(1);

    doc.setFontSize(10);
    doc.setFont(undefined, "bold");
    doc.text("DATOS DEL CONTRIBUYENTE", 14, 36);

    doc.autoTable({
        startY: 40,
        theme: "grid",
        styles: {
            fontSize: 8,
            cellPadding: 2
        },
        headStyles: {
            fillColor: [234, 243, 248],
            textColor: [0, 0, 0]
        },
        body: [
            ["RUC", ruc, "Periodo", d.periodo],
            ["Razón social", razonSocial, "Fecha de presentación", fechaPresentacion],
            ["Número de orden", numeroOrden, "Tipo de moneda", tipoMoneda],
            ["Tipo de declaración", tipoDeclaracion, "", ""]
        ]
    });

    doc.setFont(undefined, "bold");
    doc.text("IGV VENTAS", 14, doc.lastAutoTable.finalY + 10);

    doc.autoTable({
        startY: doc.lastAutoTable.finalY + 14,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Concepto", "Casilla base", "Base", "Casilla tributo", "Tributo"]],
        body: [
            ["Ventas netas gravadas", "100", monedaPDF(casilla100), "101", monedaPDF(casilla101)],
            ["Ventas no gravadas", "105", monedaPDF(casilla105), "-", "-"]
        ]
    });

    doc.setFont(undefined, "bold");
    doc.text("IGV COMPRAS", 14, doc.lastAutoTable.finalY + 10);

    doc.autoTable({
        startY: doc.lastAutoTable.finalY + 14,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Concepto", "Casilla base", "Base", "Casilla tributo", "Tributo"]],
        body: [
            ["Compras netas destinadas a ventas gravadas", "107", monedaPDF(casilla107), "108", monedaPDF(casilla108)]
        ]
    });

    doc.setFont(undefined, "bold");
    doc.text("RENTA", 14, doc.lastAutoTable.finalY + 10);

    doc.autoTable({
        startY: doc.lastAutoTable.finalY + 14,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Concepto", "Casilla", "Base / Porcentaje", "Tributo"]],
        body: [
            ["Ingresos netos", "301 / 312", monedaPDF(casilla301), monedaPDF(casilla312)],
            ["Coeficiente", "380", formato(casilla380) + "%", ""],
            ["Porcentaje", "315", formato(casilla315) + "%", ""]
        ]
    });

    doc.addPage();
    encabezado(2);

    doc.setFont(undefined, "bold");
    doc.setFontSize(10);
    doc.text("DETERMINACIÓN DE LA DEUDA - IGV", 14, 36);

    doc.autoTable({
        startY: 40,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Concepto", "Casilla", "Importe"]],
        body: [
            ["Impuesto resultante o saldo a favor", "140", monedaPDF(casilla140)],
            ["Saldo a favor del periodo anterior", "145", monedaPDF(casilla145)],
            ["Tributo a pagar o saldo a favor", "184", monedaPDF(casilla184)],
            ["Percepciones declaradas en el periodo", "171", monedaPDF(casilla171)],
            ["Saldo de percepciones de periodos anteriores", "168", monedaPDF(casilla168)],
            ["Saldo de percepciones no aplicadas", "164", monedaPDF(casilla164)],
            ["Retenciones declaradas en el periodo", "179", monedaPDF(casilla179)],
            ["Saldo de retenciones de periodos anteriores", "176", monedaPDF(casilla176)],
            ["Saldo de retenciones no aplicadas", "165", monedaPDF(casilla165)],
            ["Sub total IGV", "681", monedaPDF(casilla681)],
            ["Pagos previos / detracciones aplicadas", "185", monedaPDF(casilla185)],
            ["Interés moratorio", "187", monedaPDF(casilla187)],
            ["Total deuda tributaria IGV", "188", monedaPDF(casilla188)]
        ]
    });

    doc.setFont(undefined, "bold");
    doc.text("DETERMINACIÓN DE LA DEUDA - RENTA", 14, doc.lastAutoTable.finalY + 10);

    doc.autoTable({
        startY: doc.lastAutoTable.finalY + 14,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Concepto", "Casilla", "Importe"]],
        body: [
            ["Impuesto resultante o saldo a favor", "302", monedaPDF(casilla302)],
            ["Saldo a favor del periodo anterior", "303", monedaPDF(casilla303)],
            ["Tributo a pagar o saldo a favor", "304", monedaPDF(casilla304)],
            ["Retenciones de tercera declaradas en el periodo", "326", monedaPDF(casilla326)],
            ["Retenciones de tercera de periodos anteriores", "327", monedaPDF(casilla327)],
            ["Compensación saldo a favor del exportador", "347", monedaPDF(casilla347)],
            ["Impuesto Temporal a los Activos Netos", "328", monedaPDF(casilla328)],
            ["Sub total renta", "682", monedaPDF(casilla682)],
            ["Pagos previos renta", "317", monedaPDF(casilla317)],
            ["Interés moratorio renta", "319", monedaPDF(casilla319)],
            ["Total deuda tributaria renta", "324", monedaPDF(casilla324)]
        ]
    });

    doc.setFont(undefined, "bold");
    doc.text("RESUMEN DE PAGO", 14, doc.lastAutoTable.finalY + 10);

    doc.autoTable({
        startY: doc.lastAutoTable.finalY + 14,
        theme: "grid",
        styles: { fontSize: 8, cellPadding: 2 },
        headStyles: { fillColor: [31, 78, 121], textColor: [255, 255, 255] },
        head: [["Tributo", "Casilla", "Importe"]],
        body: [
            ["IGV", "188", monedaPDF(casilla188)],
            ["Renta", "324", monedaPDF(casilla324)],
            ["Total pago", "", monedaPDF(casilla188 + casilla324)]
        ]
    });

    doc.setFontSize(8);
    doc.setFont(undefined, "normal");
    doc.text(
        "Nota: Reporte auxiliar tipo PDT 0621 generado con fines académicos y de auditoría. No reemplaza la declaración oficial ante SUNAT.",
        14,
        285
    );

    doc.save("reporte_auxiliar_pdt_0621.pdf");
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
    document.getElementById("contingencias").innerText = "Las contingencias aparecerán después del cálculo.";
    ultimoCalculo = null;
}
</script>

</body>
</html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}
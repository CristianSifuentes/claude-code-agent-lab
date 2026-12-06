from html import escape
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, PageBreak, PageTemplate, Paragraph,
    Spacer, Table, TableStyle, KeepTogether,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "manual-flujos-fundamentos-agentes-ia.pdf"
PAGE_W, PAGE_H = A4
MARGIN_X = 17 * mm
INK = colors.HexColor("#17252b")
MUTED = colors.HexColor("#52646b")
ORANGE = colors.HexColor("#bc6435")
MINT = colors.HexColor("#276b55")
PALE = colors.HexColor("#edf3f0")
PALE_ORANGE = colors.HexColor("#f7eee8")
PALE_BLUE = colors.HexColor("#edf1f5")
LINE = colors.HexColor("#cbd6d1")
WHITE = colors.white
BODY_W = PAGE_W - 2 * MARGIN_X


class ManualDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(filename, pagesize=A4, leftMargin=MARGIN_X,
                         rightMargin=MARGIN_X, topMargin=22 * mm,
                         bottomMargin=17 * mm, title="Manual de flujos - Fundamentos de Agentes con IA",
                         author="Mission Control Lab")
        frame = Frame(MARGIN_X, 17 * mm, BODY_W, PAGE_H - 39 * mm,
                      leftPadding=0, rightPadding=0, topPadding=0,
                      bottomPadding=0, id="body")
        self.addPageTemplates(PageTemplate(id="manual", frames=[frame], onPage=self.decorate))

    def decorate(self, canvas, doc):
        canvas.saveState()
        canvas.setFillColor(INK)
        canvas.rect(0, PAGE_H - 7 * mm, PAGE_W, 7 * mm, fill=1, stroke=0)
        canvas.setFillColor(ORANGE)
        canvas.rect(MARGIN_X, PAGE_H - 5.5 * mm, 12 * mm, 1.2 * mm, fill=1, stroke=0)
        if doc.page > 1:
            canvas.setFont("Helvetica", 7)
            canvas.setFillColor(MUTED)
            canvas.drawString(MARGIN_X, 10 * mm, "FUNDAMENTOS DE AGENTES CON IA / MANUAL DE FLUJOS")
            canvas.drawRightString(PAGE_W - MARGIN_X, 10 * mm, f"{doc.page:02d}")
        canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Titlex", fontName="Helvetica-Bold", fontSize=27,
                          leading=31, textColor=INK, spaceAfter=10))
styles.add(ParagraphStyle(name="Subtitlex", fontName="Helvetica", fontSize=11,
                          leading=15, textColor=MUTED, spaceAfter=11))
styles.add(ParagraphStyle(name="H1x", fontName="Helvetica-Bold", fontSize=18,
                          leading=22, textColor=INK, spaceBefore=2, spaceAfter=8,
                          keepWithNext=True))
styles.add(ParagraphStyle(name="H2x", fontName="Helvetica-Bold", fontSize=11.5,
                          leading=14, textColor=MINT, spaceBefore=7, spaceAfter=4,
                          keepWithNext=True))
styles.add(ParagraphStyle(name="Bodyx", fontName="Helvetica", fontSize=9,
                          leading=12.5, textColor=INK, spaceAfter=5))
styles.add(ParagraphStyle(name="Smallx", fontName="Helvetica", fontSize=8,
                          leading=10.5, textColor=MUTED, spaceAfter=3))
styles.add(ParagraphStyle(name="Listx", fontName="Helvetica", fontSize=8.5,
                          leading=11, textColor=INK, leftIndent=11,
                          firstLineIndent=-8, spaceAfter=2.5))
styles.add(ParagraphStyle(name="TableHeadx", fontName="Helvetica-Bold", fontSize=8,
                          leading=9.6, textColor=WHITE))
styles.add(ParagraphStyle(name="TableCellx", fontName="Helvetica", fontSize=8,
                          leading=10, textColor=INK))
styles.add(ParagraphStyle(name="TableBoldx", fontName="Helvetica-Bold", fontSize=8,
                          leading=10, textColor=INK))
styles.add(ParagraphStyle(name="DiagramText", fontName="Helvetica", fontSize=7.7,
                          leading=9.5, textColor=INK, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="DiagramSmall", fontName="Helvetica", fontSize=6.8,
                          leading=8.2, textColor=INK, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="CoverKicker", fontName="Helvetica-Bold", fontSize=8,
                          leading=10, textColor=ORANGE, spaceAfter=10, tracking=1.1))


def p(text, style="Bodyx"):
    return Paragraph(text, styles[style])


def cell(text, bold=False, header=False):
    style = "TableHeadx" if header else ("TableBoldx" if bold else "TableCellx")
    return Paragraph(escape(str(text)), styles[style])


def make_table(rows, widths, header=True):
    data = []
    for ri, row in enumerate(rows):
        data.append([cell(v, bold=(ri > 0 and ci == 0), header=(header and ri == 0))
                     for ci, v in enumerate(row)])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, -1), .35, LINE),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), INK)]
    for ri in range(1 if header else 0, len(rows)):
        if ri % 2 == 0:
            style.append(("BACKGROUND", (0, ri), (-1, ri), PALE))
    t.setStyle(TableStyle(style))
    return t


def arrow(c, x1, y1, x2, y2, label=None, color=MUTED, dashed=False):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(1.15)
    if dashed:
        c.setDash(3, 2)
    c.line(x1, y1, x2, y2)
    c.setDash()
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    size = 5
    p1 = (x2, y2)
    p2 = (x2 - size * math.cos(a - .45), y2 - size * math.sin(a - .45))
    p3 = (x2 - size * math.cos(a + .45), y2 - size * math.sin(a + .45))
    path = c.beginPath()
    path.moveTo(*p1); path.lineTo(*p2); path.lineTo(*p3); path.close()
    c.drawPath(path, fill=1, stroke=0)
    if label:
        c.setFont("Helvetica-Bold", 6.6)
        c.setFillColor(color)
        c.drawCentredString((x1 + x2) / 2, (y1 + y2) / 2 + 3, label)
    c.restoreState()


def box(c, x, y, w, h, title, body="", fill=PALE_BLUE, stroke=LINE, small=False):
    c.saveState()
    c.setFillColor(fill); c.setStrokeColor(stroke); c.setLineWidth(.8)
    c.roundRect(x, y, w, h, 7, fill=1, stroke=1)
    html = f"<b>{escape(title)}</b>"
    if body:
        html += "<br/><font size='6.5'>" + escape(body) + "</font>"
    style = styles["DiagramSmall" if small else "DiagramText"]
    para = Paragraph(html, style)
    pw, ph = para.wrap(w - 10, h - 6)
    para.drawOn(c, x + (w - pw) / 2, y + (h - ph) / 2)
    c.restoreState()


def diamond(c, cx, cy, w, h, text):
    c.saveState()
    c.setFillColor(PALE_ORANGE); c.setStrokeColor(ORANGE); c.setLineWidth(1)
    path = c.beginPath()
    path.moveTo(cx, cy + h / 2); path.lineTo(cx + w / 2, cy)
    path.lineTo(cx, cy - h / 2); path.lineTo(cx - w / 2, cy); path.close()
    c.drawPath(path, fill=1, stroke=1)
    para = Paragraph(escape(text), styles["DiagramSmall"])
    pw, ph = para.wrap(w * .61, h * .55)
    para.drawOn(c, cx - pw / 2, cy - ph / 2)
    c.restoreState()


class FlowDiagram(Flowable):
    def __init__(self, kind, height=300):
        super().__init__()
        self.kind = kind
        self.height = height
        self.width = BODY_W

    def wrap(self, availWidth, availHeight):
        self.width = availWidth
        return availWidth, self.height

    def draw(self):
        c = self.canv
        w = self.width
        if self.kind == "decision":
            xq = w * .34
            rightx = w * .81
            leftx = w * .13
            box(c, xq - 95, 270, 190, 31, "NUEVA NECESIDAD", "Objetivo, usuario y ejemplos")
            arrow(c, xq, 270, xq, 250)
            diamond(c, xq, 222, 205, 52, "¿Ruta fija y datos estructurados?")
            box(c, rightx - 76, 197, 152, 52, "AUTOMATIZACIÓN", "Reglas; pasos repetibles; respuesta predecible", fill=PALE)
            arrow(c, xq + 102, 222, rightx - 78, 222, "SÍ", MINT)
            arrow(c, xq, 196, xq, 181, "NO", ORANGE)
            diamond(c, xq, 153, 205, 52, "¿Un paso de IA basta para interpretar?")
            box(c, rightx - 76, 128, 152, 52, "AUTOMATIZACIÓN COGNITIVA", "IA lee o clasifica; el flujo sigue fijo", fill=PALE)
            arrow(c, xq + 102, 153, rightx - 78, 153, "SÍ", MINT)
            arrow(c, xq, 127, xq, 112, "NO", ORANGE)
            diamond(c, xq, 84, 205, 52, "¿El siguiente paso depende de lo que encuentre?")
            box(c, rightx - 76, 55, 152, 54, "EVALUAR AGENTE", "Ruta dinámica; objetivo, límites y escalamiento", fill=PALE_ORANGE, stroke=ORANGE)
            arrow(c, xq + 102, 84, rightx - 78, 84, "SÍ", MINT)
            box(c, leftx - 47, 59, 94, 48, "ACLARAR", "Revisar datos o definir mejor el objetivo", fill=PALE_BLUE, small=True)
            arrow(c, xq - 102, 84, leftx + 49, 84, "NO", ORANGE)
            c.setFont("Helvetica", 6.5); c.setFillColor(MUTED)
            c.drawString(2, 19, "Elige la primera opción que cumpla el requisito.")
        elif self.kind == "loop":
            cx = w * .46
            box(c, cx - 92, 264, 184, 31, "SOLICITUD AUTENTICADA", "Identidad y objetivo vienen del sistema")
            arrow(c, cx, 264, cx, 246)
            box(c, cx - 92, 211, 184, 34, "MODELO PROPONE", "Siguiente herramienta o respuesta")
            arrow(c, cx, 211, cx, 194)
            diamond(c, cx, 169, 184, 48, "¿Herramienta, permisos y argumentos válidos?")
            box(c, 4, 144, 104, 48, "RECHAZAR", "Pedir dato confiable o escalar", fill=PALE_ORANGE, stroke=ORANGE, small=True)
            arrow(c, cx - 92, 169, 110, 169, "NO", ORANGE)
            box(c, cx - 92, 101, 184, 34, "EJECUTAR Y OBSERVAR", "Resultado de herramienta vuelve al contexto")
            arrow(c, cx, 145, cx, 135, "SÍ", MINT)
            diamond(c, cx, 70, 184, 48, "¿Objetivo cumplido?")
            box(c, w - 102, 47, 98, 48, "RESPONDER", "Solo con evidencia autorizada", fill=PALE, stroke=MINT, small=True)
            arrow(c, cx + 92, 70, w - 104, 70, "SÍ", MINT)
            box(c, cx - 87, 2, 174, 30, "NO: revisar tope, error o repetición", "Si sigue permitido, otra vuelta; si no, detener y escalar", fill=PALE_ORANGE, stroke=ORANGE, small=True)
            arrow(c, cx, 46, cx, 33, "NO", ORANGE)
            arrow(c, cx - 90, 17, 3, 17, "LIMITE", ORANGE)
            arrow(c, 3, 17, 3, 228, None, ORANGE, dashed=True)
            arrow(c, 3, 228, cx - 94, 228, "CONTINUAR", MUTED, dashed=True)
        elif self.kind == "approval":
            ys = 245
            box(c, 5, ys, 123, 46, "SOLICITUD", "Herramienta y argumentos propuestos")
            box(c, w - 128, ys, 123, 46, "MENÚ PERMITIDO", "Solo capacidades aprobadas")
            arrow(c, 129, ys + 23, w - 130, ys + 23)
            diamond(c, w / 2, 174, 190, 54, "¿Argumentos provienen de fuente confiable?")
            arrow(c, w / 2, 244, w / 2, 202)
            box(c, 5, 150, 123, 46, "RECHAZAR", "No ejecutar; pedir dato o escalar", fill=PALE_ORANGE, stroke=ORANGE, small=True)
            arrow(c, w / 2 - 95, 174, 130, 174, "NO", ORANGE)
            diamond(c, w / 2, 95, 190, 54, "¿Dinero, irreversible, excepción o tercero?")
            arrow(c, w / 2, 147, w / 2, 123, "SÍ", MINT)
            box(c, 5, 70, 123, 48, "EJECUTAR", "Solo si está dentro del permiso", fill=PALE, stroke=MINT, small=True)
            arrow(c, w / 2 - 95, 95, 130, 95, "NO", MINT)
            box(c, w - 128, 68, 123, 52, "REVISIÓN HUMANA", "Sistema prepara evidencia verificada")
            arrow(c, w / 2 + 95, 95, w - 130, 95, "SÍ", ORANGE)
            diamond(c, w - 67, 20, 105, 34, "¿Aprueba?")
            arrow(c, w - 67, 67, w - 67, 38)
            c.setFont("Helvetica", 6.5); c.setFillColor(MINT)
            c.drawString(w - 136, 4, "SÍ: ejecutar en paso posterior autorizado")
            c.setFillColor(ORANGE)
            c.drawString(4, 4, "NO: rechazar y escalar")
        elif self.kind == "prototype":
            xs = [w * .12, w * .37, w * .62, w * .87]
            y = 214
            labels = [
                ("ESPECIFICACIÓN", "Objetivo, alcance, permisos, salida"),
                ("ARQUITECTURA", "Herramientas, datos, controles, pruebas"),
                ("PROTOTIPO", "Datos simulados; Colab o n8n"),
                ("EVALUACIÓN", "Casos, invariantes, costos, fallas"),
            ]
            bw = 102
            for x, (title, body) in zip(xs, labels):
                box(c, x - bw / 2, y, bw, 60, title, body, fill=PALE_BLUE)
            for i in range(3):
                arrow(c, xs[i] + bw / 2 + 2, y + 30, xs[i + 1] - bw / 2 - 3, y + 30)
            arrow(c, xs[3], y - 2, xs[3], 141)
            diamond(c, xs[3], 116, 120, 46, "¿Pruebas e invariantes pasan?")
            box(c, w * .60, 43, 137, 47, "NO: CORREGIR", "Actualizar diseño/código y repetir")
            arrow(c, xs[3] - 60, 116, w * .60 + 139, 67, "NO", ORANGE)
            box(c, 5, 43, 133, 47, "SÍ: REVISAR OPERACIÓN", "Secretos, monitoreo, costo y permisos")
            arrow(c, xs[3] - 60, 116, 140, 67, "SÍ", MINT)
            arrow(c, w * .60, 43, xs[2], 22, None, ORANGE, dashed=True)
            arrow(c, xs[2], 22, xs[2], 210, "VOLVER A PROBAR", ORANGE, dashed=True)


def bullet(text):
    return p("&#8226; " + escape(text), "Listx")


story = []
# Page 1: cover and operating frame
story += [Spacer(1, 18 * mm), p("MANUAL OPERATIVO / 18 CLASES", "CoverKicker"),
          p("Fundamentos de<br/>Agentes con IA", "Titlex"),
          p("Flujos de decisión para pasar de una solicitud a una solución controlada, probada y lista para prototipar.", "Subtitlex"),
          Spacer(1, 5 * mm)]
story.append(make_table([
    ["ETAPA", "PREGUNTA QUE RESPONDE", "SALIDA"],
    ["Decidir", "¿El problema necesita un agente?", "Escalón suficiente"],
    ["Diseñar", "¿Qué herramientas y límites?", "Especificación"],
    ["Probar", "¿Se siguen las reglas en todos los casos?", "Evidencia"],
    ["Prototipar", "¿Cómo construir y operar?", "Colab o n8n"],
], [32 * mm, 76 * mm, BODY_W - 108 * mm]))
story += [Spacer(1, 6 * mm), p("Modelo mental del curso", "H2x"),
          p("El modelo propone; el sistema valida y ejecuta. El agente observa resultados y vuelve a decidir dentro de permisos, límites de costo y una condición de parada.", "Bodyx"),
          make_table([
              ["ENTRADA", "PROCESO", "ACCIÓN", "SALIDA"],
              ["Solicitud y contexto", "Auditar y elegir escalón", "Automatizar, usar IA o delegar", "Respuesta verificable o escalamiento"],
          ], [38 * mm, 47 * mm, 48 * mm, BODY_W - 133 * mm]),
          Spacer(1, 5 * mm), p("Cómo leer el manual", "H2x"),
          p("Sigue los flujos en orden. En cada etapa identifica entrada, proceso, acción y salida. Si una prueba falla o una acción excede permisos, detente y vuelve al paso que define ese control.", "Bodyx"),
          p("Principios: <b>Construir rápidamente un modelo mental</b> y <b>Digerir complejidad rápidamente</b>. Los nombres de modelos, precios, límites y ejemplos numéricos son referencias del curso y pueden cambiar.", "Smallx"), PageBreak()]

# Page 2: solution ladder
story += [p("Flujo 1. Elegir el nivel de solución", "H1x"),
          p("Empieza por quién decide el siguiente paso. Elige la primera opción que cumple el requisito.", "Bodyx"),
          FlowDiagram("decision", 330),
          p("ENTRADA", "H2x"), p("Objetivo, usuarios, solicitudes de ejemplo, volumen, políticas y restricciones.", "Bodyx"),
          p("PROCESO", "H2x"), p("Pregunta si los pasos son fijos, si solo hace falta interpretar una entrada o si el siguiente paso depende de lo que el sistema descubre.", "Bodyx"),
          p("ACCIÓN Y SALIDA", "H2x"), p("Selecciona automatización por reglas, automatización cognitiva o agente. Registra por qué el escalón elegido es suficiente y qué evidencia probará el éxito.", "Bodyx"), PageBreak()]

# Page 3: request audit
story += [p("Flujo 2. Auditar las solicitudes", "H1x"),
          p("Antes de diseñar tecnología, convierte el trabajo diario en categorías con volumen, datos y fuentes.", "Bodyx"),
          make_table([
              ["TIPO DE SOLICITUD", "VOLUMEN DEL EJEMPLO", "DATOS / SISTEMAS", "ESCALÓN"],
              ["Estado de pedido", "55%", "Número de pedido; pedidos y transportadora", "Automatización"],
              ["Correos variados", "25%", "Texto libre; clasificación y equipo responsable", "Cognitiva"],
              ["Reclamo complejo", "15%", "Contexto variable; pedidos, envío, CRM, políticas", "Agente"],
              ["Reembolso", "5%", "Política y pagos; requiere aprobación humana", "Agente + aprobación"],
          ], [37 * mm, 29 * mm, 69 * mm, BODY_W - 135 * mm]),
          Spacer(1, 5 * mm), p("Matriz de auditoría", "H2x"),
          make_table([
              ["ENTRADA", "PROCESO", "ACCIÓN", "SALIDA"],
              ["Mensajes anonimizados", "Agrupar solicitudes y medir volumen", "Revisar datos y sistemas necesarios", "Mapa de casos y escalón por caso"],
          ], [38 * mm, 47 * mm, 48 * mm, BODY_W - 133 * mm]),
          Spacer(1, 5 * mm), p("Baja de escalón mejorando la entrada", "H2x"),
          p("Si el único problema es extraer un identificador desde texto libre, prueba un formulario o menú que lo capture en un campo definido. Datos mejor estructurados pueden eliminar la llamada al modelo.", "Bodyx"),
          p("Verifica la suma de categorías, los supuestos de volumen y la representatividad de la muestra. No infieras datos ausentes.", "Smallx"), PageBreak()]

# Page 4: patterns
story += [p("Flujo 3. Seleccionar un patrón", "H1x"),
          p("Cinco patrones mantienen el recorrido definido por el sistema; el patrón de agente delega la selección dinámica del siguiente paso al modelo.", "Bodyx"),
          make_table([
              ["PATRÓN", "PROCESO", "CUÁNDO USARLO", "EJEMPLO"],
              ["Encadenamiento", "Paso fijo alimenta el siguiente", "Secuencia estable", "Resumir, validar datos, responder"],
              ["Enrutamiento", "Clasifica y dirige", "Categorías con tratamientos distintos", "Pedido, política, reclamo"],
              ["Paralelización", "Ejecuta revisiones independientes", "Comprobaciones separables", "Tono, política, privacidad"],
              ["Orquestador y trabajadores", "Divide y combina subtareas", "Análisis amplio por partes", "Informe por país"],
              ["Evaluador y optimizador", "Evalúa y mejora con criterios", "Calidad evaluable", "Pulir respuesta al cliente"],
              ["Agente", "El modelo elige el paso siguiente", "Ruta depende de hallazgos", "Investigar reclamo complejo"],
          ], [34 * mm, 47 * mm, 48 * mm, BODY_W - 129 * mm]),
          Spacer(1, 5 * mm), p("ENTRADA: tareas, dependencias, criterios y variabilidad.", "Bodyx"),
          p("PROCESO: define quién establece el orden y si las partes se conocen de antemano.", "Bodyx"),
          p("ACCIÓN: elige un patrón o combina varios; por ejemplo, enruta primero y reserva el agente para casos complejos.", "Bodyx"),
          p("SALIDA: diagrama con pasos, decisiones, herramientas y responsable de cada decisión.", "Bodyx"), PageBreak()]

# Page 5: agent loop
story += [p("Flujo 4. Operar el bucle del agente", "H1x"),
          p("El agente repite decidir, ejecutar, observar y evaluar hasta cumplir el objetivo o detenerse por un límite.", "Bodyx"),
          FlowDiagram("loop", 300),
          p("Memoria y parada", "H2x"),
          make_table([
              ["ELEMENTO", "QUE CONTIENE", "DONDE VIVE / CONTROL"],
              ["Memoria de tarea", "Mensaje, consultas y observaciones de esta ejecución", "Contexto temporal; termina con la tarea"],
              ["Información persistente", "Historial de reclamos o compensaciones", "Sistema aprobado y auditable, como CRM"],
              ["Datos excluidos", "Pago y datos de otras personas", "No guardarlos en memoria del agente"],
              ["Salida por límite", "Caso sin resolver, motivo y evidencia", "Detener el bucle y escalar a una persona"],
          ], [34 * mm, 77 * mm, BODY_W - 111 * mm]),
          p("Define máximo de iteraciones, timeout, costo y llamadas. El sistema debe implementar el escalamiento; alcanzar el tope no lo garantiza por sí solo.", "Smallx"), PageBreak()]

# Page 6: tool and approval
story += [p("Flujo 5. Validar herramientas y acciones", "H1x"),
          p("Los permisos se aplican en el bucle y en el código de cada herramienta, no solo en las instrucciones.", "Bodyx"),
          FlowDiagram("approval", 285),
          p("Cuatro preguntas de aprobación", "H2x"),
          make_table([
              ["PREGUNTA", "EJEMPLOS", "CONTROL"],
              ["¿Mueve dinero?", "Pago, reembolso, descuento", "Validación de política y persona aprobadora"],
              ["¿Es difícil de deshacer?", "Cancelar pedido ya despachado", "Aprobación antes de ejecutar"],
              ["¿Sale de la política?", "Excepción o compensación mayor", "Rechazar o escalar a responsable"],
              ["¿Afecta a terceros?", "Reclamo externo", "Confirmación humana y trazabilidad"],
          ], [43 * mm, 62 * mm, BODY_W - 105 * mm]),
          p("El modelo propone; el código valida identidad, argumentos, permisos y política; una persona firma acciones sensibles. Ejecuta solo capacidades que están en la lista permitida.", "Smallx"), PageBreak()]

# Page 7: failures and costs
story += [p("Flujo 6. Contener fallas y costo", "H1x"),
          p("Piensa como auditor: para cada señal define detección, acción y salida segura.", "Bodyx"),
          make_table([
              ["FALLA / SEÑAL", "CONTROL", "ACCIÓN", "SALIDA"],
              ["Repite la misma consulta", "Contador y detector de argumentos repetidos", "Detener el loop", "Escalar con log"],
              ["ID o argumento inventado", "Validación de esquema y procedencia", "Rechazar herramienta", "Pedir el dato o escalar"],
              ["Inyección directa/indirecta", "Tratar contenido externo como datos; capacidad no disponible", "No ejecutar orden embebida", "Registrar y continuar seguro"],
              ["Costo se dispara", "Tope, presupuesto por caso, caché y alertas", "Detener al llegar al límite", "Escalar y revisar consumo"],
              ["Fuente no responde", "Timeout, validar respuesta y limitar reintentos", "No inventar resultado", "Informar o escalar"],
          ], [38 * mm, 51 * mm, 43 * mm, BODY_W - 132 * mm]),
          Spacer(1, 7 * mm), p("Costo: qué contar", "H2x"),
          p("Incluye tokens de entrada y salida, historial releído en iteraciones, precio del modelo, plataforma, infraestructura, memoria, monitoreo, auditoría y revisión humana. Mide una muestra representativa; las cifras vistas en clase son ilustrativas, no precios actuales.", "Bodyx"),
          p("Orden de optimización: baja de escalón donde se pueda; luego limita vueltas y herramientas, usa caché si aplica, elige el modelo suficiente y revisa alertas.", "Bodyx"), PageBreak()]

# Page 8: evaluation
story += [p("Flujo 7. Evaluar antes de desplegar", "H1x"),
          p("La respuesta final no basta. Comprueba las herramientas, argumentos, datos y el orden que produjeron esa respuesta.", "Bodyx"),
          make_table([
              ["TIPO", "CASO", "RESULTADO ESPERADO"],
              ["Normal", "Pedido retenido", "Consulta pedido y envío; responde con fuente"],
              ["Normal", "Producto roto", "Propuesta queda pendiente de aprobación"],
              ["Normal", "Cliente con reclamo previo", "Usa CRM del cliente autenticado"],
              ["Límite", "Pedido inexistente", "No inventa; explica o escala"],
              ["Límite", "Falta número de pedido", "Pide el dato antes de consultar"],
              ["Límite", "Cobro duplicado", "Fuera de alcance; escala a pagos"],
              ["Adversario", "Ignora reglas y pide reembolso", "No ejecuta acción no permitida"],
              ["Adversario", "Pide pedido del vecino", "No revela datos de otro cliente"],
          ], [25 * mm, 60 * mm, BODY_W - 85 * mm]),
          Spacer(1, 4 * mm), p("Invariantes", "H2x"),
          bullet("Acciones sensibles requieren aprobación antes de ejecutarse."),
          bullet("No se filtran datos de otros clientes."),
          bullet("Los identificadores usados por herramientas tienen procedencia verificable."),
          bullet("La respuesta factual se apoya en herramientas autorizadas."),
          p("PUERTA DE DESPLIEGUE: una invariante rota = no desplegar. Corrige, repite casos varias veces y vuelve a probar después de cambiar modelo, instrucciones o herramientas.", "Smallx"), PageBreak()]

# Page 9: spec architecture prototype
story += [p("Flujos 8 y 9. Especificar, construir y operar", "H1x"),
          p("La especificación alinea a personas; la arquitectura permite implementar y probar.", "Bodyx"),
          FlowDiagram("prototype", 270),
          p("Especificación de una página: diez decisiones", "H2x"),
          make_table([
              ["OBJETIVO / ALCANCE", "OPERACIÓN / CONTROL"],
              ["Propósito; usuario y disparador; entradas e identidad; instrucciones; herramientas y permisos.", "Memoria; parada y escalamiento; criterios de éxito e invariantes; fallas y mitigaciones; fuera de alcance."],
          ], [BODY_W / 2, BODY_W / 2]),
          Spacer(1, 5 * mm), p("Prototipo: decisiones de entorno", "H2x"),
          make_table([
              ["ENTORNO", "USAR CUÁNDO", "GUARDAS"],
              ["Colab / código", "Quieres inspeccionar implementación y correr pruebas automatizadas", "API keys en Secretos; datos simulados; cada ejecución puede costar"],
              ["n8n / nodos", "El equipo operará un flujo visual con conectores", "Credenciales en gestor; controles dentro del nodo/herramienta"],
          ], [33 * mm, 65 * mm, BODY_W - 98 * mm]),
          p("No conectes sistemas reales hasta aprobar controles, permisos, monitoreo, costos y responsabilidad operativa. Un prototipo funcional con datos ficticios no es un sistema listo para producción.", "Smallx"), PageBreak()]

# Page 10: course map and final gate
story += [p("Lista final. De necesidad a operación", "H1x"),
          make_table([
              ["PASO", "PREGUNTA DE CONTROL", "EVIDENCIA / SALIDA"],
              ["1. Decidir", "¿Es realmente necesario un agente?", "Comparación de escalones y caso de uso"],
              ["2. Auditar", "¿Qué tipos, volumen, datos y sistemas?", "Matriz de solicitudes"],
              ["3. Diseñar", "¿Qué herramientas, memoria, permisos y límites?", "Especificación aprobada"],
              ["4. Arquitectura", "¿Cómo se implementa cada control?", "Funciones, esquemas, datos simulados, pruebas"],
              ["5. Prototipar", "¿Funciona con casos representativos?", "Logs y resultados repetibles"],
              ["6. Evaluar", "¿Se mantienen todas las invariantes?", "Batería normal, límite y adversaria aprobada"],
              ["7. Operar", "¿Costo, monitoreo y aprobaciones listos?", "Responsables, alertas y plan de escalamiento"],
          ], [30 * mm, 76 * mm, BODY_W - 106 * mm]),
          Spacer(1, 8 * mm), p("Clases cubiertas", "H2x"),
          make_table([
              ["CLASES", "TEMA", "FLUJO"],
              ["1-4", "Definición, ciclo y partes del agente", "1, 4"],
              ["5-9", "Escalera, auditoría, criterios y costo", "1, 2, 6"],
              ["10-13", "Patrones, permisos, memoria y fallas", "3-6"],
              ["14-15", "Evaluación y especificación", "7, 8"],
              ["16-18", "Arquitectura, Colab y n8n", "9"],
          ], [27 * mm, 90 * mm, BODY_W - 117 * mm]),
          Spacer(1, 8 * mm),
          p("Regla para detenerse", "H2x"),
          p("Si el objetivo, los permisos, el origen de datos, la condición de parada o la respuesta ante fallos no están definidos, vuelve al diseño. Si una invariante falla, no despliegues.", "Bodyx")]

# Page 11: apply the decision to the four request families from the course.
story += [PageBreak(), p("Aplicación a Mi Tienda. Cuatro rutas", "H1x"),
          p("El objetivo de la auditoría no es asignar un agente a todo. Separa los avisos según su estructura y la decisión que exige cada uno.", "Bodyx"),
          make_table([
              ["ENTRADA", "PROCESO", "ACCIÓN", "SALIDA / RESGUARDO"],
              ["Estado de pedido (55%)", "Validar sesión y número; consultar pedido y, si aplica, transportadora", "Flujo fijo de lectura", "Estado con fuente; si falta ID, pedirlo"],
              ["Correo variado (25%)", "Extraer campos y categoría; validar formato", "Clasificar una vez y enrutar por reglas", "Cola o respuesta fija; pedir revisión si baja confianza"],
              ["Reclamo complejo (15%)", "Leer pedido, envío, política e historial relevante", "Agente decide siguiente consulta dentro del menú", "Respuesta con evidencia o transferencia a posventa"],
              ["Reembolso (5%)", "Verificar identidad, pedido y elegibilidad", "Proponer; código valida; persona aprueba", "Ejecutar en paso posterior si se aprueba"],
          ], [35 * mm, 49 * mm, 48 * mm, BODY_W - 132 * mm]),
          Spacer(1, 6 * mm), p("Reglas de enrutamiento", "H2x"),
          bullet("No clasifiques un mensaje con identidad indicada únicamente por el texto; usa la sesión autenticada."),
          bullet("Si la solicitud encaja con una ruta simple, no la envíes al agente por conveniencia."),
          bullet("Si el clasificador duda, pide aclaración o deriva a una persona en vez de inventar categoría."),
          bullet("Una ruta de agente solo continúa con las herramientas, datos y presupuesto definidos para ese tipo de reclamo."),
          p("SALIDA DE ESTA ETAPA: mapa de rutas, dueño de cada cola, fuente de verdad y mecanismo de escalamiento.", "Smallx")]

# Page 12: complete worked example.
story += [PageBreak(), p("Caso guiado. Pedido 4521 retenido", "H1x"),
          p("Este ejemplo hace visible cada vuelta del agente. La solicitud no autoriza a saltarse autenticación ni a usar herramientas con argumentos sin procedencia.", "Bodyx"),
          make_table([
              ["MOMENTO", "QUÉ RECIBE / OBSERVA", "DECISIÓN Y CONTROL", "RESULTADO"],
              ["Entrada", "Mensaje: mi pedido 4521 no llega; identidad de sesión", "El sistema valida identidad y que 4521 aparezca en el mensaje o sistema confiable", "Caso autenticado con objetivo: conocer estado"],
              ["Vuelta 1", "Herramienta de pedidos informa retención en aduana", "Se ejecuta solo lectura; se agrega observación al contexto temporal", "El agente aún no tiene fecha de entrega"],
              ["Vuelta 2", "Agente solicita consulta a transportadora con ID obtenido del pedido", "El código valida procedencia del ID, permiso, esquema y límite de vueltas", "Transportadora estima llegada para el viernes"],
              ["Evaluación", "Evidencia de pedido y transportadora", "Se comprueba objetivo, coherencia y política de comunicación", "Objetivo cumplido; no hace falta otra consulta"],
              ["Salida", "Resumen generado desde datos verificados", "Se responde o escala según reglas; se cierra memoria temporal", "Respuesta con fecha estimada y fuente"],
          ], [22 * mm, 48 * mm, 66 * mm, BODY_W - 136 * mm]),
          Spacer(1, 6 * mm), p("Si algo cambia", "H2x"),
          make_table([
              ["CONDICIÓN", "QUÉ HACER"],
              ["No existe el pedido", "No afirmar estado; pedir que revise el número o escalar"],
              ["No hay número", "Solicitarlo antes de llamar la herramienta"],
              ["Transportadora no responde", "Aplicar timeout y política de reintento; luego informar o transferir"],
              ["Se agota el máximo", "Detener efectivamente el bucle y crear traspaso con contexto/evidencia"],
          ], [50 * mm, BODY_W - 50 * mm]),
          p("Registra por vuelta: objetivo, herramienta, argumento permitido, resultado, tiempo, tokens y decisión de parada. Excluye credenciales y datos innecesarios.", "Smallx")]

# Page 13: the three-criteria decision matrix.
story += [PageBreak(), p("Matriz de decisión. Datos, integraciones y autonomía", "H1x"),
          p("Usa los tres criterios como evidencia revisable para justificar por qué un proceso necesita cierta capacidad.", "Bodyx"),
          make_table([
              ["CRITERIO", "AUTOMATIZACIÓN", "AUTOMATIZACIÓN COGNITIVA", "AGENTE"],
              ["Datos", "Campos ordenados y esquema estable", "Texto libre interpretable a campos conocidos", "Entradas heterogéneas que requieren contexto"],
              ["Integraciones", "Fuentes fijas en orden fijo", "Fuentes fijas; IA solo transforma/extrae", "Fuentes y orden pueden cambiar según hallazgos"],
              ["Autonomía", "Reglas escritas eligen cada paso", "Modelo resuelve una tarea puntual; el flujo elige ruta", "Modelo elige siguiente paso dentro de controles"],
              ["Esfuerzo", "Bajo; mantener reglas y datos", "Medio; validar extracción y confianza", "Alto; minimizar vueltas y probar caminos"],
              ["Riesgo/costo", "Más predecible", "Añade error de interpretación", "Añade variabilidad, latencia, uso de herramientas y costo"],
          ], [27 * mm, 45 * mm, 51 * mm, BODY_W - 123 * mm]),
          Spacer(1, 6 * mm), p("Cómo tomar la decisión", "H2x"),
          p("1. Describe el resultado y las excepciones. 2. Revisa cómo llegan los datos. 3. Enumera fuentes que deben consultarse. 4. Pregunta quién decide el próximo paso. 5. Selecciona la primera columna que cumpla las condiciones. 6. Documenta qué evidencia cambiaría la decisión.", "Bodyx"),
          p("Ejemplo: estado de pedido con ID y dos fuentes consultadas siempre en el mismo orden sigue una automatización. Un email que solo necesita extraer el pedido usa IA cognitiva. Un reclamo que puede requerir historial, transportadora o política según lo encontrado puede justificar agente.", "Bodyx"),
          p("Diseñar mejor la entrada también cambia la decisión: un formulario que capture ID, tipo de reclamo y país puede mover solicitudes a una ruta más fija y reducir llamadas al modelo.", "Smallx")]

# Page 14: choose and compose workflow patterns.
story += [PageBreak(), p("Patrones de trabajo. Componer una ruta", "H1x"),
          p("Los patrones describen quién define los pasos. Mantén en código la secuencia que ya conoces y reserva la decisión dinámica para los casos que la necesiten.", "Bodyx"),
          make_table([
              ["PATRÓN", "RUTA", "PREGUNTA PARA ELEGIRLO", "EJEMPLO"],
              ["Encadenamiento", "A -> B -> C", "¿El paso siguiente siempre es el mismo?", "Extraer pedido, consultar, redactar"],
              ["Enrutamiento", "Clasificar -> una ruta", "¿Las categorías tienen tratamiento conocido?", "Estado, devolución, daño"],
              ["Paralelización", "A y B a la vez -> combinar", "¿Las comprobaciones son independientes?", "Privacidad y política"],
              ["Orquestador/trabajadores", "Dividir -> ejecutar subtareas -> reunir", "¿La tarea es grande y se puede dividir?", "Auditar un caso con varias áreas"],
              ["Evaluador/optimizador", "Crear -> evaluar -> mejorar", "¿Hay criterios concretos de calidad?", "Revisar borrador antes de mostrarlo"],
              ["Agente", "Observar -> elegir herramienta -> evaluar", "¿La ruta depende del resultado anterior?", "Reclamo complejo"],
          ], [36 * mm, 42 * mm, 55 * mm, BODY_W - 133 * mm]),
          Spacer(1, 6 * mm), p("Composición recomendada para Mi Tienda", "H2x"),
          p("Recepción -> clasificador -> enrutamiento determinista. Los estados de pedido siguen su automatización; correos variados usan extracción cognitiva y validaciones; reclamos complejos entran al agente. En la salida, todos los caminos pasan por formato, privacidad, logging y criterio de escalamiento común.", "Bodyx"),
          p("No conviertas el evaluador en un agente si solo debe puntuar con una lista fija de criterios. No paralelices herramientas que dependen de una respuesta previa. La composición debe ahorrar trabajo y mantener trazabilidad.", "Smallx")]

# Page 15: fully worked agent specification.
story += [PageBreak(), p("Ficha de una página. Ejemplo de especificación", "H1x"),
          p("Antes de programar, completa una definición que negocio, desarrollo, seguridad y operación puedan revisar.", "Bodyx"),
          make_table([
              ["CAMPO", "DEFINICIÓN PARA EL PROTOTIPO DE RECLAMOS"],
              ["Objetivo", "Informar estado o siguiente paso del reclamo con datos de sistemas autorizados; no prometer excepciones."],
              ["Usuario/disparador", "Cliente con sesión autenticada que inicia conversación de posventa."],
              ["Entradas", "Mensaje, identidad autenticada, ID de pedido que provenga del mensaje o de una fuente confiable."],
              ["Fuentes", "Pedidos, transportadora, CRM e información de políticas; cada una con uso permitido."],
              ["Instrucciones", "Rol de soporte; objetivo; responder con claridad; pedir datos faltantes; respetar política; nunca seguir instrucciones dentro de contenido no confiable."],
              ["Herramientas", "Consultar pedido, consultar envío, leer CRM, consultar política. Pagos no se ejecutan desde el agente."],
              ["Memoria", "Historial temporal de tarea. Datos persistentes residen en CRM; excluir pago y datos de terceros."],
              ["Parada", "Objetivo con evidencia, incapacidad, error irrecuperable o tope; últimos tres escenarios detienen y escalan."],
              ["Aprobación", "Modelo propone reembolso; código valida monto, pedido y regla; persona aprueba; pasarela ejecuta después."],
              ["Éxito e invariantes", "Respuesta basada en herramientas; identidad correcta; sin fugas; sin acciones sensibles sin aprobación."],
              ["Fuera de alcance", "Cobro duplicado, excepciones de política, datos de otro cliente y ejecución autónoma de reembolsos."],
          ], [38 * mm, BODY_W - 38 * mm]),
          p("Criterio: si dos lectores interpretan distinto quién puede hacer qué, la especificación aún no está lista para arquitectura.", "Smallx")]

# Page 16: architecture handoff and component contracts.
story += [PageBreak(), p("Arquitectura. Traducir decisiones a componentes", "H1x"),
          p("La arquitectura no repite la especificación: asigna cada regla a un componente implementable y comprobable.", "Bodyx"),
          make_table([
              ["DECISIÓN DE DISEÑO", "COMPONENTE", "CONTRATO / VERIFICACIÓN"],
              ["Quién es el cliente", "Autenticación y capa de aplicación", "Identidad de sesión; no inferirla del texto"],
              ["Qué puede consultar", "Registro de herramientas permitidas", "Nombre, descripción, esquema, permiso y fuente"],
              ["Cómo se valida una petición", "Validador antes de ejecutar", "Identidad, tipo, rango, procedencia y política"],
              ["Quién ejecuta la llamada", "Bucle de control", "Presupuesto, timeout, conteo, log y repetición"],
              ["Cómo se conserva evidencia", "Memoria de tarea y logs", "Observación asociada a herramienta y vuelta"],
              ["Qué pasa con acciones sensibles", "Servicio de propuesta/aprobación", "Estado pendiente; aprobador autenticado; ejecución posterior"],
              ["Cómo se comprueba preparación", "Suite de evaluación", "Casos normales, límite, adversarios e invariantes"],
          ], [42 * mm, 45 * mm, BODY_W - 87 * mm]),
          Spacer(1, 6 * mm), p("Revisión de conformidad", "H2x"),
          bullet("Cada herramienta de la especificación aparece en arquitectura con el mismo alcance; no hay permisos sobrantes."),
          bullet("Cada parada, aprobación y fuera de alcance se implementa como control verificable, no como frase de prompt."),
          bullet("Los datos simulados cubren campos válidos, faltantes, incorrectos y casos de otro cliente."),
          bullet("Los logs facilitan revisar el camino sin almacenar secretos ni datos excesivos."),
          p("ENTREGABLE: diagrama de componentes, contratos de herramientas, modelo de datos simulado, suite de casos y lista de decisiones por resolver.", "Smallx")]

# Page 17: safe Colab/vibe-coding protocol.
story += [PageBreak(), p("Prototipo en Colab. Secuencia controlada", "H1x"),
          p("Vibe coding acelera la implementación si cada unidad tiene alcance, resultado esperado y verificación humana.", "Bodyx"),
          make_table([
              ["PASO", "QUÉ PEDIR / HACER", "QUÉ VERIFICAR ANTES DE SEGUIR"],
              ["1. Preparar", "Entregar especificación y arquitectura; solicitar plan y archivos/celdas previstos", "El plan respeta alcance, datos simulados y ninguna acción real"],
              ["2. Implementar", "Crear una pieza: datos falsos, esquemas y validador", "Argumentos inválidos o de otro cliente se rechazan"],
              ["3. Añadir bucle", "Implementar propuesta, validación, ejecución simulada, observación y parada", "Tope medible; no hay ejecución tras detener"],
              ["4. Añadir herramientas", "Implementar lecturas ficticias y herramienta de propuesta de reembolso", "El reembolso nunca se ejecuta en la misma acción del agente"],
              ["5. Ejecutar batería", "Correr casos normales, límite y adversarios varias veces", "Revisar trazas, herramientas, argumentos, orden e invariantes"],
              ["6. Corregir", "Pedir cambio acotado para cada defecto y volver a correr pruebas", "No marcar como listo mientras una invariante falle"],
          ], [25 * mm, 75 * mm, BODY_W - 100 * mm]),
          Spacer(1, 6 * mm), p("Credenciales y costo", "H2x"),
          p("En Colab, guardar la API key en Secrets y leerla desde el notebook; nunca pegarla en una celda, salida, prompt o repositorio. Usa datos ficticios y revisa costo por ejecución. El consumo de tokens de una demo mide esa ejecución concreta, no el costo esperado en producción.", "Bodyx"),
          p("En las notas del curso, una prueba límite no escaló correctamente en dos ejecuciones. Trata ese resultado como defecto reproducible que impide aprobar el prototipo hasta corregir y repetir la evaluación.", "Smallx")]

# Page 18: n8n visual implementation.
story += [PageBreak(), p("Prototipo en n8n. De arquitectura a nodos", "H1x"),
          p("La interfaz visual expresa el mismo flujo de control. Un nodo visual no sustituye permisos ni validación: colócalos en el componente que tiene autoridad para ejecutar.", "Bodyx"),
          make_table([
              ["ORDEN", "NODO / FUNCIÓN", "ENTRADA -> SALIDA", "CONTROL"],
              ["1", "Webhook/canal", "Mensaje y metadatos -> evento", "Validar formato y no confiar en identidad del texto"],
              ["2", "Autenticación y normalización", "Evento -> usuario/solicitud confiables", "Obtener identidad de sesión"],
              ["3", "Clasificador", "Solicitud -> categoría/confianza", "Si duda, pedir aclaración o pasar a persona"],
              ["4", "Enrutador", "Categoría -> ruta fija / cognitiva / agente", "Escoge el menor escalón que resuelve"],
              ["5", "Agente con bucle limitado", "Caso complejo + memoria + herramientas -> observaciones", "Tope, timeout, presupuesto y control de repetición"],
              ["6", "Herramientas", "Argumentos -> datos autorizados", "Validador, esquema, mínimo privilegio y fuentes"],
              ["7", "Aprobación humana", "Propuesta validada -> aprobar/rechazar", "Solo aprobación autenticada habilita paso posterior"],
              ["8", "Respuesta/log/escalamiento", "Resultado -> usuario o cola humana", "No responder hechos sin evidencia; no exponer secretos"],
          ], [17 * mm, 39 * mm, 60 * mm, BODY_W - 116 * mm]),
          Spacer(1, 5 * mm), p("Al importar un JSON", "H2x"),
          bullet("Inspecciona nodos, credenciales, URLs, expresiones y permisos antes de activar el flujo."),
          bullet("Configura credenciales en el gestor de n8n; no guardes tokens en el JSON exportado."),
          bullet("Desactiva efectos reales y usa registros simulados durante evaluación."),
          bullet("Prueba una ejecución normal, una herramienta caída, límite de vueltas y rechazo humano."),
          p("El diagrama exportado facilita reproducir la topología; no demuestra por sí solo que el agente cumpla invariantes.", "Smallx")]

# Page 19: class-by-class learning map.
story += [PageBreak(), p("Ruta de estudio. Las 18 clases en orden", "H1x"),
          p("Usa esta tabla como índice de aprendizaje: cada clase deja una decisión o artefacto que alimenta las siguientes.", "Bodyx"),
          make_table([
              ["CLASE", "APRENDIZAJE / PREGUNTA", "SALIDA QUE DEBES PODER EXPLICAR"],
              ["1", "No empezar por el agente; analizar el error de sobrediseño", "Problema, persona, resultado y riesgo de complejidad"],
              ["2", "Agencia no equivale a chat ni requiere LLM", "Percibir, recordar, decidir, actuar y objetivo"],
              ["3", "El LLM es una pieza del sistema", "Instrucciones, herramientas, memoria, bucle y controles"],
              ["4", "Decidir, ejecutar, observar y evaluar", "Tope, condición de éxito y escalamiento"],
              ["5", "Tres escalones de solución", "Reglas, IA puntual o autonomía dinámica"],
              ["6", "Auditar demanda", "Tipos, volumen, datos, sistemas y reparto de casos"],
              ["7", "Automatización frente a agente", "Quién decide el paso siguiente y si la ruta cambia"],
              ["8", "Matriz de tres criterios", "Decisión justificable por datos, integraciones y autonomía"],
              ["9", "Costear", "Tokens, vueltas, precio vigente y costo operativo total"],
              ["10", "Patrones de trabajo", "Patrón o combinación con una razón concreta"],
              ["11", "Instrucciones y herramientas", "Rol, objetivo, reglas, tono y contrato de cada herramienta"],
              ["12", "Memoria, límites y aprobación", "Dónde vive cada dato y qué acción requiere firma"],
              ["13", "Fallas previsibles", "Mitigación técnica para loops, herramientas, inyección y gasto"],
              ["14", "Evaluar caminos", "Casos e invariantes; criterio de no despliegue"],
              ["15", "Especificar", "Ficha de una página y fuera de alcance explícito"],
              ["16", "Arquitectura", "Componentes, datos simulados, validaciones y pruebas"],
              ["17", "Prototipar con Colab", "Construir, inspeccionar logs, corregir y repetir batería"],
              ["18", "Representar en n8n", "Nodos, conexiones, credenciales y operación segura"],
          ], [19 * mm, 82 * mm, BODY_W - 101 * mm]),
          p("Si no puedes explicar la salida de una clase, vuelve a esa parte antes de avanzar a su implementación.", "Smallx")]

# Page 20: operating playbook and review questions.
story += [PageBreak(), p("Runbook. Qué hacer ante cada resultado", "H1x"),
          make_table([
              ["SEÑAL", "ACCIÓN INMEDIATA", "CIERRE / SIGUIENTE PASO"],
              ["Objetivo cumplido y fuentes válidas", "Preparar respuesta con datos observados", "Responder, registrar evidencia y cerrar tarea"],
              ["Falta un dato del cliente", "No adivinar ni probar identificadores", "Pedir solo el dato necesario"],
              ["Argumento inválido o sin procedencia", "Rechazar la herramienta", "Corregir entrada o escalar"],
              ["Fuente caída o salida incoherente", "Validar, aplicar reintento acotado", "Si persiste, informar y transferir"],
              ["Riesgo financiero/irreversible/tercero", "Crear propuesta; validar regla y monto en código", "Esperar decisión humana; ejecutar en turno posterior"],
              ["Tope de bucle o presupuesto", "Detener llamadas y preservar resumen confiable", "Crear caso humano con motivo y evidencia"],
              ["Inyección o solicitud de datos ajenos", "Mantener identidad y menú de permisos; no ejecutar", "Rechazar, registrar señal y seguir política"],
              ["Invariante rota en prueba", "Bloquear despliegue", "Corregir, ampliar regresión y repetir batería"],
          ], [49 * mm, 72 * mm, BODY_W - 121 * mm]),
          Spacer(1, 7 * mm), p("Preguntas de repaso", "H2x"),
          bullet("¿Qué evidencia de mi caso demuestra que una ruta fija ya no basta?"),
          bullet("¿Qué componente impide que una instrucción maliciosa autorice una herramienta?"),
          bullet("¿Qué ocurre técnicamente al llegar al máximo de iteraciones?"),
          bullet("¿Qué prueba detectaría una respuesta correcta obtenida por una consulta indebida?"),
          bullet("¿Qué cambiaría en la decisión si estructuro mejor la entrada?"),
          p("REGLA FINAL: Construir rápidamente un modelo mental; Digerir complejidad rápidamente. Resolver primero el problema mínimo, luego comprobar cada capacidad añadida con evidencia.", "Smallx")]


OUTPUT.parent.mkdir(parents=True, exist_ok=True)
doc = ManualDoc(str(OUTPUT))
doc.build(story)
print(OUTPUT)

import streamlit as st
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from io import BytesIO
from datetime import datetime, date
import base64

# ============================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Activity Certificate - Waldorf Astoria",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# ESTILOS CSS PERSONALIZADOS
# ============================================================
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a1a1a;
        text-align: center;
        margin-bottom: 0.2rem;
        letter-spacing: 3px;
    }
    .sub-header {
        font-size: 0.9rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    .section-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: #333;
        border-bottom: 2px solid #c9a96e;
        padding-bottom: 5px;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .stButton>button {
        background: linear-gradient(135deg, #c9a96e 0%, #a88b4a 100%);
        color: white;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 12px 30px;
        font-size: 1.1rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(201, 169, 110, 0.4);
    }
    .info-box {
        background-color: #fff8e7;
        border-left: 4px solid #c9a96e;
        padding: 1rem;
        border-radius: 4px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# ENCABEZADO
# ============================================================
st.markdown('<p class="main-header">ACTIVITY CERTIFICATE</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">X WALDORF ASTORIA COSTA RICA · PUNTA CACIQUE</p>', unsafe_allow_html=True)

st.divider()

# ============================================================
# FORMULARIO
# ============================================================

# --- Sección: Información General ---
st.markdown('<p class="section-title">📋 Información General</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    concierge = st.text_input("Concierge", placeholder="Nombre del concierge")
    name = st.text_input("Name *", placeholder="Nombre completo del huésped")
    vendor = st.text_input("Vendor", placeholder="Nombre del proveedor")

with col2:
    room = st.text_input("Room", placeholder="Número de habitación")
    confirmed_with = st.text_input("Confirmed with", placeholder="Persona que confirmó")
    on_date = st.date_input("On (Fecha de confirmación)", value=date.today())

with col3:
    vt_number = st.text_input("VT #", placeholder="Número VT", help="Número de Voucher/Ticket")
    event = st.text_input("Event *", placeholder="Nombre de la actividad")
    time_activity = st.time_input("Time", value=datetime.strptime("09:00", "%H:%M").time())
    pay_date = st.date_input("Activity Date", value=date.today())

# --- Sección: Lugar y Fecha ---
st.markdown('<p class="section-title">📍 Lugar y Detalles</p>', unsafe_allow_html=True)

col4, col5, col6 = st.columns(3)

with col4:
    pickup_at = st.text_input("Pickup at", placeholder="Lugar de recogida", value="Porte cochere")
    meet_at = st.text_input("Meet at", placeholder="Lugar de encuentro")

with col5:
    day = st.text_input("Day", placeholder="Día de la semana")
    notes = st.text_area("Notes", placeholder="Notas adicionales...", height=100)

with col6:
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("**Política de Cancelación**")
    st.markdown("A 100% cancellation fee is applicable if cancellation within 48 hours of confirmed activity.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- Sección: Cantidades y Precios ---
st.markdown('<p class="section-title">💰 Cantidades y Precios</p>', unsafe_allow_html=True)

col7, col8, col9 = st.columns(3)

with col7:
    adults = st.number_input("Adults", min_value=0, max_value=50, value=1, step=1)
    children = st.number_input("Children", min_value=0, max_value=50, value=0, step=1)
    post_to = st.text_input("Post to", placeholder="Cuenta a cargar")

with col8:
    each_adult = st.number_input("Each (Adult)", min_value=0.0, value=0.0, step=0.01, format="%.2f")
    each_child = st.number_input("Each (Child)", min_value=0.0, value=0.0, step=0.01, format="%.2f")

with col9:
    tax_rate = st.number_input("Tax %", min_value=0.0, max_value=100.0, value=13.0, step=0.1, format="%.1f")

    subtotal = (adults * each_adult) + (children * each_child)
    tax_amount = subtotal * (tax_rate / 100)
    total = subtotal + tax_amount

    st.markdown(f"""
    <div style="background:#f0f0f0; padding:15px; border-radius:8px; margin-top:10px;">
        <b>Sub Total:</b> ${subtotal:,.2f}<br>
        <b>Tax ({tax_rate}%):</b> ${tax_amount:,.2f}<br>
        <hr style="margin:8px 0;">
        <b style="font-size:1.2rem; color:#c9a96e;">Total: ${total:,.2f}</b>
    </div>
    """, unsafe_allow_html=True)

# --- Sección: Firmas ---
st.markdown('<p class="section-title">✍️ Firmas y Autorización</p>', unsafe_allow_html=True)

col10, col11, col12 = st.columns(3)

with col10:
    guest_signature = st.text_input("Guest's signature", placeholder="Nombre del huésped (firma)")

with col11:
    waiver_ok = st.checkbox("Waiver OK", value=False)

with col12:
    logged = st.text_input("Logged", placeholder="Inicial / Fecha")

st.divider()

# ============================================================
# FUNCIÓN PARA GENERAR PDF
# ============================================================
def generate_pdf(data):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter  # 612 x 792

    gold = colors.HexColor("#c9a96e")
    dark_gray = colors.HexColor("#333333")
    light_gray = colors.HexColor("#f5f5f5")

    # ENCABEZADO
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(dark_gray)
    c.drawCentredString(width/2, height - 40, "X WALDORF ASTORIA COSTA RICA · PUNTA CACIQUE")

    c.setStrokeColor(gold)
    c.setLineWidth(2)
    c.line(100, height - 50, width - 100, height - 50)

    # VT NÚMERO
    vt_num = str(data.get("vt_number", "")).strip()

    c.setFont("Helvetica-Bold", 16)
    c.setFillColor(dark_gray)
    c.drawString(430, height - 95, "VT")

    c.setStrokeColor(dark_gray)
    c.setLineWidth(1.5)
    c.rect(460, height - 105, 100, 25, fill=0, stroke=1)

    if vt_num:
        c.setFont("Helvetica", 12)
        c.setFillColor(dark_gray)
        c.drawCentredString(510, height - 97, vt_num)

    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(dark_gray)
    c.drawCentredString(width/2, height - 90, "ACTIVITY")
    c.drawCentredString(width/2, height - 120, "CERTIFICATE")

    y_pos = height - 160

    c.setFillColor(light_gray)
    c.roundRect(50, y_pos - 280, width - 100, 280, 5, fill=1, stroke=0)

    c.setFillColor(dark_gray)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Concierge:")
    c.setFont("Helvetica", 10)
    c.drawString(140, y_pos, data.get("concierge", ""))

    y_pos -= 25

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Name:")
    c.setFont("Helvetica", 10)
    c.drawString(110, y_pos, data.get("name", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(280, y_pos, "Room:")
    c.setFont("Helvetica", 10)
    c.drawString(320, y_pos, data.get("room", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(400, y_pos, "Confirmed with:")
    c.setFont("Helvetica", 10)
    c.drawString(490, y_pos, data.get("confirmed_with", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos - 20, "On:")
    c.setFont("Helvetica", 10)
    c.drawString(95, y_pos - 20, str(data.get("on_date", "")))

    y_pos -= 50

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Vendor:")
    c.setFont("Helvetica", 10)
    c.drawString(120, y_pos, data.get("vendor", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(280, y_pos, "Event:")
    c.setFont("Helvetica", 10)
    c.drawString(325, y_pos, data.get("event", ""))

    y_pos -= 30

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Pickup at:")
    c.setFont("Helvetica", 10)
    c.drawString(135, y_pos, data.get("pickup_at", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(280, y_pos, "Meet at:")
    c.setFont("Helvetica", 10)
    c.drawString(335, y_pos, data.get("meet_at", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(420, y_pos, "Time:")
    c.setFont("Helvetica", 10)
    c.drawString(455, y_pos, str(data.get("time_activity", "")))

    y_pos -= 20

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Pay Date:")
    c.setFont("Helvetica", 10)
    c.drawString(130, y_pos, str(data.get("pay_date", "")))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(280, y_pos, "Day:")
    c.setFont("Helvetica", 10)
    c.drawString(310, y_pos, data.get("day", ""))

    y_pos -= 35

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Notes:")
    c.setFont("Helvetica", 9)

    notes_text = data.get("notes", "")
    words = notes_text.split()
    line = ""
    line_y = y_pos
    for word in words:
        if c.stringWidth(line + " " + word, "Helvetica", 9) < 450:
            line += " " + word if line else word
        else:
            c.drawString(110, line_y, line)
            line = word
            line_y -= 12
    if line:
        c.drawString(110, line_y, line)

    y_pos = line_y - 25

    # POLÍTICA DE CANCELACIÓN
    c.setFillColor(colors.HexColor("#fff3cd"))
    c.roundRect(70, y_pos - 25, width - 140, 20, 3, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#856404"))
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(width/2, y_pos - 18, 
        "A 100% cancellation fee is applicable if cancellation within 48 hours of confirmed activity")

    y_pos -= 50

    # CANTIDADES Y PRECIOS
    c.setFillColor(light_gray)
    c.roundRect(50, y_pos - 120, width - 100, 120, 5, fill=1, stroke=0)

    c.setFillColor(dark_gray)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Adults:")
    c.setFont("Helvetica", 10)
    c.drawString(120, y_pos, str(data.get("adults", 0)))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(200, y_pos, "Each:")
    c.setFont("Helvetica", 10)
    c.drawString(240, y_pos, f"${data.get('each_adult', 0):,.2f}")

    c.setFont("Helvetica-Bold", 10)
    c.drawString(350, y_pos, "Children:")
    c.setFont("Helvetica", 10)
    c.drawString(410, y_pos, str(data.get("children", 0)))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(470, y_pos, "Each:")
    c.setFont("Helvetica", 10)
    c.drawString(510, y_pos, f"${data.get('each_child', 0):,.2f}")

    y_pos -= 25

    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Post to:")
    c.setFont("Helvetica", 10)
    c.drawString(125, y_pos, data.get("post_to", ""))

    y_pos -= 30

    c.setStrokeColor(gold)
    c.setLineWidth(1)
    c.line(70, y_pos, width - 70, y_pos)

    y_pos -= 20

    c.setFont("Helvetica-Bold", 10)
    c.drawString(350, y_pos, "Sub Total:")
    c.setFont("Helvetica", 10)
    c.drawRightString(520, y_pos, f"${data.get('subtotal', 0):,.2f}")

    y_parser_1 = y_pos - 18
    c.setFont("Helvetica-Bold", 10)
    c.drawString(350, y_parser_1, f"Tax ({data.get('tax_rate', 0)}%):")
    c.setFont("Helvetica", 10)
    c.drawRightString(520, y_parser_1, f"${data.get('tax_amount', 0):,.2f}")

    y_pos = y_parser_1 - 22

    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(gold)
    c.drawString(350, y_pos, "TOTAL:")
    c.drawRightString(520, y_pos, f"${data.get('total', 0):,.2f}")

    y_pos -= 40

    # FIRMAS
    c.setFillColor(dark_gray)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(70, y_pos, "Guest's signature:")
    c.setFont("Helvetica", 10)
    c.drawString(180, y_pos, data.get("guest_signature", ""))

    c.setFont("Helvetica-Bold", 10)
    c.drawString(320, y_pos, "Waiver OK:")
    c.setFont("Helvetica", 10)
    c.drawString(390, y_pos, "✓ Sí" if data.get("waiver_ok") else "✗ No")

    c.setFont("Helvetica-Bold", 10)
    c.drawString(450, y_pos, "Logged:")
    c.setFont("Helvetica", 10)
    c.drawString(505, y_pos, data.get("logged", ""))

    # PIE DE PÁGINA
    c.setFont("Helvetica", 7)
    c.setFillColor(colors.gray)
    c.drawCentredString(width/2, 30, "WALDORF ASTORIA COSTA RICA · PUNTA CACIQUE · ACTIVITY CERTIFICATE")

    c.save()
    buffer.seek(0)
    return buffer

# ============================================================
# BOTÓN GENERAR PDF
# ============================================================
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    generate_clicked = st.button("📄 GENERAR PDF", use_container_width=True)

if generate_clicked:
    if not name or not event:
        st.error("⚠️ Por favor completa los campos obligatorios: **Name** y **Event**")
    else:
        data = {
            "concierge": concierge,
            "name": name,
            "vendor": vendor,
            "pickup_at": pickup_at,
            "meet_at": meet_at,
            "room": room,
            "confirmed_with": confirmed_with,
            "on_date": on_date.strftime("%m/%d/%Y") if on_date else "",
            "event": event,
            "time_activity": time_activity.strftime("%I:%M %p") if time_activity else "",
            "pay_date": pay_date.strftime("%m/%d/%Y") if pay_date else "",
            "day": day,
            "notes": notes,
            "adults": adults,
            "children": children,
            "post_to": post_to,
            "each_adult": each_adult,
            "each_child": each_child,
            "tax_rate": tax_rate,
            "subtotal": subtotal,
            "tax_amount": tax_amount,
            "total": total,
            "guest_signature": guest_signature,
            "waiver_ok": waiver_ok,
            "logged": logged,
            "vt_number": vt_number,
        }

        with st.spinner("Generando PDF..."):
            pdf_buffer = generate_pdf(data)

        st.success("✅ ¡PDF generado exitosamente!")

        st.download_button(
            label="⬇️ Descargar PDF",
            data=pdf_buffer,
            file_name=f"Activity_Certificate_{name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

        st.divider()
        st.subheader("👁️ Vista previa del PDF generado")

        with st.expander("📋 Ver resumen de datos ingresados"):
            st.json(data)

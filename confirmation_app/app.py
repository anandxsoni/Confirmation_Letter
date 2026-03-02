from datetime import datetime
from flask import Flask, render_template, request, send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4
import os

app = Flask(__name__, static_folder='static', template_folder='templates')


# 🔹 Date Format Function → 01-FEB-26
def format_date(date_string):
    date_obj = datetime.strptime(date_string, "%Y-%m-%d")
    return date_obj.strftime("%d-%b-%y").upper()


@app.route('/')
def form():
    return render_template('form.html')


@app.route('/generate', methods=['POST'])
def generate_pdf():

    # 🔹 Get Form Data
    title = request.form['title']
    employee_name = request.form['employee_name']
    designation = request.form['designation']
    department = request.form['department']
    signatory_name = request.form['signatory_name']
    signatory_designation = request.form['signatory_designation']

    # 🔹 Format Dates
    date = format_date(request.form['date'])
    appointment_date = format_date(request.form['appointment_date'])
    probation_effective = format_date(request.form['probation_effective'])
    confirmation_effective = format_date(request.form['confirmation_effective'])

    # 🔹 File Setup
    file_name = f"{employee_name}_Confirmation_Letter.pdf"
    file_path = os.path.join(app.root_path, file_name)

    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=30,
        bottomMargin=40
    )

    elements = []
    styles = getSampleStyleSheet()
    normal = styles["Normal"]

    # ==============================
    # 🔹 SMALLER LOGO (TOP LEFT)
    # ==============================
    logo_path = os.path.join(app.root_path, 'static', 'logo.png')
    if os.path.exists(logo_path):
        logo = Image(logo_path, width=1.8 * inch, height=0.7 * inch)
        logo.hAlign = 'LEFT'
        elements.append(logo)

    elements.append(Spacer(1, 10))

    # ==============================
    # 🔹 DATE (Below Logo - Left)
    # ==============================
    elements.append(Paragraph(f"<b>Date:</b> {date}", normal))
    elements.append(Spacer(1, 25))

    # ==============================
    # 🔹 LETTER CONTENT
    # ==============================
    content = f"""
    To,<br/>
    {title} {employee_name}<br/>
    Designation: {designation}<br/>
    Department: {department}<br/><br/>

    <b>Subject: Confirmation of Employment</b><br/><br/>

    Dear {title} {employee_name},<br/><br/>

    With reference to your Appointment Letter dated {appointment_date}, 
    we are pleased to inform you that you have successfully completed 
    your probation period with effect from {probation_effective}.<br/><br/>

    Based on your performance and contribution, your employment is hereby 
    confirmed in the position of {designation} with effect from 
    {confirmation_effective}.<br/><br/>

    All other terms and conditions of your employment shall remain unchanged 
    as per your Appointment Letter and company policies.<br/><br/>

    We appreciate your efforts and look forward to your continued contribution.<br/><br/>

    Wishing you success in your professional journey with us.<br/><br/>

    For Tandhan PolyPlast Ltd<br/><br/><br/>

    Authorized Signatory<br/><br/>

    Name: {signatory_name}<br/>
    Designation: {signatory_designation}
    """

    elements.append(Paragraph(content, normal))

    # 🔹 Build PDF
    doc.build(elements)

    return send_file(file_path, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
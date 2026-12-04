from fpdf import FPDF

def create_pdf():
    pdf = FPDF(orientation='L', unit='mm', format='A4')
    pdf.add_page()
    pdf.set_font('Arial', 'B', 12)
    
    # Title
    pdf.cell(0, 10, 'Medications Table', 0, 1, 'C')
    pdf.ln(10)
    
    # Column names
    columns = ['Serial No.', 'Medication', 'Strength (mg)', 'Dosage']
    column_widths = [30, 70, 50, 40]
    for i, column in enumerate(columns):
        pdf.cell(column_widths[i], 10, column, 1, 0, 'C')
    pdf.ln()
    
    # Data
    data = [
        [1, 'Axcer', '90', '1-0-1'],
        [2, 'Ecosprin', '75', '0-1-0'],
        [3, 'Dytor Plus', '10/25', '½-0-0'],
        [4, 'Concor', '1.25', '0-0-1'],
        [5, 'Pantop', '40', '1-0-0'],
        [6, 'Rosuvac', '20', '0-0-1'],
        [7, 'Diaprid M2', '', '1-0-1'],
        [8, 'Sitapride M', '100/500', '0-1-0'],
        [9, 'Dapo-Bis', '10/2.5', '0-1-0'],
        [10, 'Prothiaden', '50', '0-0-1'],
        [11, 'Naltrexone', '50', '0-0-1'],
        [12, 'Laurazepam', '2 mg', '0-0-2'],
        [13, 'Clonazepam', '0.5 mg', '0-0-1'],
    ]
    
    for row in data:
        for i, item in enumerate(row):
            pdf.cell(column_widths[i], 10, str(item), 1)
        pdf.ln()
    
    # Save the PDF
    pdf.output('medications_table.pdf')

create_pdf()

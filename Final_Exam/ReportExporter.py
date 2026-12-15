from Final_Exam import ReportExporter, ReportLogger

def export_report(report_data, file_path):
    with open(file_path, 'w') as file:
        file.write(report_data)
    print(f"Report exported to {file_path}")


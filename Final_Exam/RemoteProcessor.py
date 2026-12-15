from CustomerReport import CustomerReport
from ProductReport import ProductReport
from ReportLogger import ReportLogger
from ReportExporter import ReportExporter
from FileReader import FileReader
from DataAnalyzer import DataAnalyzer

class RemoteProcessor:

    def _init__(self, report_type, file_path, export_destination):
        self._reader  = FileReader()
        self._analyzer = DataAnalyzer()
        self._logger = ReportLogger()

    def generateReport(self, report_type, file_path, files, dest = "console"):

        if isinstance (files, str):
            files = [files]

        exporter = ReportExporter(dest)
        results = []

        for file in files:
            self._logger.log(f"Generating {report_type} report for file: {file}")
            try:
                report = self.__selectReport(report_type, file, exporter)
                result = report.generate_report()
                results.append(result)
                self._logger.log(f"Report generated successfully for file: {file}")
            except Exception as e:
                self._logger.log(f"Error generating report for file: {file}. Error: {str(e)}")

        return results

    def __selectReport(self, report_type, file_path, exporter):
        if report_type == "customer":
            return CustomerReport(file_path, self._reader, self._analyzer, exporter)
        elif report_type == "product":
            return ProductReport(file_path, self._reader, self._analyzer, exporter)
        else:
            raise ValueError(f"Invalid report type: {report_type}. Supported types are 'customer' and 'product'.")

    
from ReportLogger import ReportLogger
from ReportExporter import ReportExporter
from FileReader import FileReader
from ReportTemplate import ReportTemplate

class CustomerReport(ReportTemplate):

    def _extractData(self):
        return self._reader.read(self._file)
    
    def _processedData(self, data):
        return "Customer with the highest number of orders: " + self._analyzer.analyze(data)["top_order"]["customer_name"]

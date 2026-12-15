#Reads data from JSON File and identifies the product with the highest number of orders.
#Results to a saved file
from Final_Exam.ReportTemplate import ReportTemplate
from ReportLogger import ReportLogger
from ReportExporter import ReportExporter
from FileReader import FileReader

class ProductReport(ReportTemplate):
    def _extractData(self):
        return self._reader.read(self._file)

    def _processedData(self, data):
        return "Product with the highest number of orders: " + self._analyzer.analyze(data)["top_order"]["product_name"]

    def _exportData(self, data):
        if self._exporter.destination == ReportExporter.CONSOLE:
            raise ValueError("Console export is not implemented for ProductReport.")
        super()._exportData(data)

        


        




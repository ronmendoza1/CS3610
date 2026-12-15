from abc import ABC, abstractmethod

class ReportTemplate(ABC):
    def __init__(self, file, reader, analyzer, exporter):
        self._file = file
        self._reader = reader
        self._analyzer = analyzer
        self._exporter = exporter

    def generate_report(self):
        data = self._extractData()
        result = self._processedData(data)
        self._exportData(result)
        return result

    @abstractmethod
    def _extractData(self):
        return self._reader.read(self._file)

    @abstractmethod
    def _processedData(self, data):

        return self._analyzer.analyze(data)

    @abstractmethod
    def _exportData(self, data):
        self._exporter.export(data)
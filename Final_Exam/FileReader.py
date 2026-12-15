import csv
import json

class FileReader:
    
    @staticmethod
    def read_json(self, path):
        with open(path, 'r') as file:
            return json.load(file)

    def read_csv(self, path):
        with open(path, 'r') as file:
            reader = csv.reader(file)
            return list(reader)

    




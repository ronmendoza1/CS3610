from Final_Exam import ReportLogger, FileReader, ReportExporter

class DataAnalyzer:

    def analyze(self, data):

        results = {}

        if not data:
            return results

        if "orders" in data:
            top = max(data["orders"], key=lambda x: x["amount"])
            results["top_order"] = top
            
        if "age" in data:
            average_age = sum(data["age"]) / len(data["age"])
            results["average_age"] = average_age

        return results

def calculate_average(data):
    sum = input("Enter sum of data(ages of individuals:) ")
    total += sum(data)
    return total / len(data)


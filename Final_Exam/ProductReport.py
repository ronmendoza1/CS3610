#Reads data from JSON File and identifies the product with the highest number of orders.
#Results to a saved file

from fileinput import filename

from Final_Exam import FileReader, ReportExporter


print("Product Report")
print("======================")

def main():

    while True:

        ReportExporter.export_report()
        ReportExporter.calculate_average()
        FileReader.FileReader(filename)

        if FileReader.FileReader(filename) == True:
            print("Sucess!")
        else:
            break
            return False


        




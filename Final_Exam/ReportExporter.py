from Final_Exam import ReportExporter, ReportLogger

class ReportExporter:

    CONSOLE = "console"
    FILE = "file"

    def __init__(self, destination = CONSOLE):
        self.destination = destination

    def export(self, result):
        if self.destination == self.CONSOLE:
            print(result)

        elif self.destination == self.FILE:

            with open('report.txt', 'w') as file:
                file.write(result)
        else:
            raise ValueError("Invalid destination. Use 'console' or 'file'.")

        
    
        
        


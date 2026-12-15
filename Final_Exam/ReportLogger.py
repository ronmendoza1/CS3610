from Final_Exam import ReportLogger
import math

def log_report (data_log):
    with open('report_log.txt', 'c') as file_log:
        file_log.write(data_log)

def main():
    if log_report == True:
        print("ReportLogger: ", ReportLogger, " has been sucessfully logged.")


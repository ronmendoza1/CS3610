Name: Ron Mendoza

Class: CS3610 (Software Engineering)

Description: This is my answers for the given problem in the Practical Component of CS3610 - Final Exam.

The question: 
An Application includes a ReportProcessor module responsible for generating reports from different data sources and exploring the results

Generating a report involves several independent subsystems:

FileReader: Reads data from JSON and CSV files.
DataAnalyzer: Processes the extracted data and calculates the required information
ReportExporter: Saves results to files or prints them to console
ReportLogger: Records report execution details and errors

The application supports two report types:
Product Report:
Customer Report:

Requirements:

1. Report processing workflow must remain consistent across all report types:
- Extract Data
- Process data to obtain useful information
- Send result to the appropriate destination

2. Each report type must implement in its own data extraction and processing operations while following same overall workflow.

3. Client code must not interact directl with FileReader, DataAnalyzer, ReportExporter, or ReportLogger. Instead it should use
a single ReportProcessor interface with an operation such as generateReport(). This operation coordinates all the necessary subsytems, including
reading the file, processing the data, exporting the result and recording execution details.

4. The app must process multiple files (for example, 2 CSV Files and one JSON File) without requiring the client to coordinate the individual subsytems.
___________________________________________________________________________________________________________________________________________________________________

#Task 1:

The design pattern combination I chose is: Template Method + Facade.

Explanation:

1. First and foremost I chose Facade as the application design pattern to implement of making a one simplified, interface to a set of subsytems, in this case doing so, will shield the client (application user) from complexity; using only RemoteProcessor which already embedds its subsystem such as FileReader, DataAnalyzer, ReportExporter, and ReportLogger in which each have a function.

Why it fits: To be more specific, and this is also shown in the UML Diagram, ReportProcessor will have a function that will generateReport (ie. ReportProcessor.generateReport()) hiding the subsytems from the client.

2. Furthermore, I will be implementing the Template Method to define the "skeleton" of an algorithm in a base class and allow the subclasses to show specific steps without modifying the structure of algorithms.

Why it fits: To be more speicfic, the Template Method works for obeying the same 3 steps
1. Type of Files (FileReader)
2. "highest orders" vs "average age of customers"
3. file vs console
___________________________________________________________________________________________________________________________________________________________________

#Task 2: On paper instead of draw.io
___________________________________________________________________________________________________________________________________________________________________

#Task 3: I've implemented them under Final_Exam folder which is remote of my repo in GitHub.
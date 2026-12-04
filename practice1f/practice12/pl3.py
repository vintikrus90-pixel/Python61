from abc import ABC, abstractmethod


class ReportGenerator(ABC):
    def __init__(self):
        self.data = None

    @abstractmethod
    def generate_report(self, data):
        pass

    @abstractmethod
    def save_report(self, filename):
        pass


class PDFReportGenerator(ReportGenerator):
    def generate_report(self, data):
        self.data = f"PDF-file: {data}"

    def save_report(self, filename):
        with open(f"{filename}.pdf", 'w', encoding='utf-8') as f:
            f.write(self.data)


class ExcelReportGenerator(ReportGenerator):
    def generate_report(self, data):
        self.data = f"Excel-file: {data}"

    def save_report(self, filename):
        with open(f"{filename}.xlsx", 'w', encoding='utf-8') as f:
            f.write(self.data)


class HTMLReportGenerator(ReportGenerator):
    def generate_report(self, data):
        self.data = (
            f"<html>\n"
            f"  <body>\n"
            f"    <div>\n"
            f"      Отчет : {data}\n"
            f"    </div>\n"
            f"  </body>\n"
            f"</html>"
        )

    def save_report(self, filename):
        with open(f"{filename}.html", 'w', encoding='utf-8') as f:
            f.write(self.data)


data = "какой нибудь текст"

pdf = PDFReportGenerator()
pdf.generate_report(data)
pdf.save_report("report")
print("PDF-отчёт сохранён")

xls = ExcelReportGenerator()
xls.generate_report(data)
xls.save_report("report")
print("Excel-отчёт сохранён")

html = HTMLReportGenerator()
html.generate_report(data)
html.save_report("«Чистая report")
print("HTML-отчёт сохранён")

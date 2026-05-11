import csv


class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):

        try:
            with open(self.filename, newline='', encoding='utf-8') as file:

                reader = csv.DictReader(file)

                self.students = []

                for row in reader:
                    self.students.append(row)

            print(f"{len(self.students)} students loaded.")

        except FileNotFoundError:
            print("Error: CSV file not found.")

        except Exception as e:
            print("Error while loading data:", e)

    def preview(self, limit=5):

        print("\nPreview:\n")

        for i, student in enumerate(self.students[:limit], start=1):

            print(f"Student {i}")
            print("-" * 30)

            print("ID:", student.get("student_id", "N/A"))
            print("Age:", student.get("age", "N/A"))
            print("Country:", student.get("country", "N/A"))
            print("GPA:", student.get("GPA", "N/A"))
            print("Final Exam Score:", student.get("final_exam_score", "N/A"))

            print()
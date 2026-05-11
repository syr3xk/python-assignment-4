class DataAnalyser:

    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):

        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):

    def __init__(self, students):
        super().__init__(students)

    def analyse(self):

        valid_students = list(filter(
            lambda s: s["final_exam_score"] != "",
            self.students
        ))

        sorted_students = sorted(
            valid_students,
            key=lambda s: float(s["final_exam_score"]),
            reverse=True
        )

        top_10 = []

        for student in sorted_students[:10]:

            top_10.append({
                "student_id": student.get("student_id", "N/A"),
                "final_exam_score": student["final_exam_score"]
            })

        self.result = {
            "total_students": len(self.students),
            "top_10": top_10
        }

    def print_results(self):

        print("=" * 30)
        print("TOP 10 STUDENTS REPORT")
        print("=" * 30)

        print("Total students:", self.result["total_students"])

        print("\nTop 10 Students:\n")

        for i, student in enumerate(self.result["top_10"], start=1):

            print(
                f"{i}. "
                f"ID: {student['student_id']} | "
                f"Final Exam Score: {student['final_exam_score']}"
            )

        print("=" * 30)

    def __str__(self):
        return f"TopStudentsAnalyser: Top 10 Students, {len(self.students)} students"
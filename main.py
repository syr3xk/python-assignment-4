from analytics import (
    FileManager,
    DataLoader,
    ResultSaver,
    Report
)

from analytics.analyser import (
    TopStudentsAnalyser,
    DataAnalyser
)


def main():

    filename = "global_university_students_performance_habits_10000.csv"

    fm = FileManager(filename)

    if not fm.check_file():
        return

    fm.create_output_folder()

    dl = DataLoader(filename)

    dl.load()
    dl.preview()

    analyser = TopStudentsAnalyser(dl.students)

    print("\nRunning analyser:\n")

    print(analyser)

    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(
        analyser.result,
        "output/result.json"
    )

    report = Report(analyser, saver)

    report.generate()


if __name__ == "__main__":
    main()
"""
FunLearners Platform — Demo
Simulates learners going through the Python course.
"""

from curriculum import build_python_course
from tracker import ProgressTracker

def simulate_learner(tracker, course, learner_id, name, language, lessons_to_complete):
    tracker.register(learner_id, name, language)
    for lesson in course.lessons[:lessons_to_complete]:
        for exercise in lesson.exercises:
            tracker.complete_exercise(learner_id, exercise.id, exercise.points)
        tracker.complete_lesson(learner_id, lesson.id)

def main():
    course = build_python_course()
    tracker = ProgressTracker()

    print(f"=== {course.title} ===")
    print(f"{course.description}")
    print(f"{course.total_lessons()} lessons · {course.total_points()} total points\n")

    # Simulate 5 learners at different stages
    learners = [
        ("L001", "Amara Osei",      "English", 4),
        ("L002", "Carlos Rivera",   "Spanish", 3),
        ("L003", "Mei Lin",         "Mandarin", 2),
        ("L004", "Fatima Al-Amin",  "Arabic",  1),
        ("L005", "Jake Thompson",   "English", 2),
    ]

    for lid, name, lang, lessons in learners:
        simulate_learner(tracker, course, lid, name, lang, lessons)

    # Print reports
    for lid, name, _, _ in learners:
        print(tracker.report(lid, course))
        print()

    # Platform summary
    total = len(learners)
    completions = sum(
        1 for lid, *_ in learners
        if tracker.get_completion_rate(lid, course) == 1.0
    )
    print(f"=== Platform Summary ===")
    print(f"Active learners   : {total}")
    print(f"Course completions: {completions}/{total}")
    avg_pts = sum(tracker.learners[lid].total_points for lid, *_ in learners) / total
    print(f"Avg points earned : {avg_pts:.0f}")

if __name__ == "__main__":
    main()

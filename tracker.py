"""
FunLearners Platform — Progress Tracker
Tracks learner progress, scores, completion state, and streaks.
"""

from dataclasses import dataclass, field
from typing import Dict, Set, List
from datetime import datetime, date


@dataclass
class LearnerProfile:
    id: str
    name: str
    language_preference: str = "English"
    joined: str = field(default_factory=lambda: date.today().isoformat())
    completed_lessons: Set[str] = field(default_factory=set)
    completed_exercises: Set[str] = field(default_factory=set)
    scores: Dict[str, int] = field(default_factory=dict)
    streak_days: int = 0
    total_points: int = 0
    last_active: str = field(default_factory=lambda: date.today().isoformat())


class ProgressTracker:
    """Tracks and reports learner progress across courses."""

    def __init__(self):
        self.learners: Dict[str, LearnerProfile] = {}

    def register(self, learner_id: str, name: str, language: str = "English") -> LearnerProfile:
        profile = LearnerProfile(id=learner_id, name=name, language_preference=language)
        self.learners[learner_id] = profile
        return profile

    def complete_exercise(self, learner_id: str, exercise_id: str, points: int):
        profile = self.learners.get(learner_id)
        if not profile:
            raise ValueError(f"Learner {learner_id} not found")
        if exercise_id in profile.completed_exercises:
            print(f"  Already completed {exercise_id} — no points added")
            return
        profile.completed_exercises.add(exercise_id)
        profile.scores[exercise_id] = points
        profile.total_points += points
        profile.last_active = date.today().isoformat()

    def complete_lesson(self, learner_id: str, lesson_id: str):
        profile = self.learners.get(learner_id)
        if not profile:
            raise ValueError(f"Learner {learner_id} not found")
        profile.completed_lessons.add(lesson_id)

    def get_completion_rate(self, learner_id: str, course) -> float:
        profile = self.learners.get(learner_id)
        if not profile or course.total_lessons() == 0:
            return 0.0
        completed = sum(
            1 for l in course.lessons if l.id in profile.completed_lessons
        )
        return completed / course.total_lessons()

    def get_badge(self, profile: LearnerProfile) -> str:
        if profile.total_points >= 200:
            return "🏆 Gold Learner"
        elif profile.total_points >= 100:
            return "🥈 Silver Learner"
        elif profile.total_points >= 50:
            return "🥉 Bronze Learner"
        else:
            return "🌱 Getting Started"

    def report(self, learner_id: str, course) -> str:
        profile = self.learners.get(learner_id)
        if not profile:
            return "Learner not found"
        rate = self.get_completion_rate(learner_id, course)
        badge = self.get_badge(profile)
        lines = [
            f"=== FunLearners Progress Report ===",
            f"Learner      : {profile.name}",
            f"Language     : {profile.language_preference}",
            f"Joined       : {profile.joined}",
            f"Badge        : {badge}",
            f"Total Points : {profile.total_points}",
            f"Completion   : {rate:.0%} ({len(profile.completed_lessons)}/{course.total_lessons()} lessons)",
            f"",
            f"Completed Lessons:",
        ]
        for lesson in course.lessons:
            status = "✅" if lesson.id in profile.completed_lessons else "⬜"
            ex_done = sum(1 for e in lesson.exercises if e.id in profile.completed_exercises)
            lines.append(f"  {status} {lesson.title} ({ex_done}/{len(lesson.exercises)} exercises)")
        return "\n".join(lines)

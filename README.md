# FunLearners Platform
 
An interactive coding education platform built to teach programming to beginners — with structured curricula, exercise tracking, multilingual support, and progress reporting.
 
Inspired by the real FunLearners nonprofit serving 500+ underserved students across 23 schools.
 
---
 
## What it does
 
- Structured **Python curriculum** — 4 lessons covering variables, loops, functions, and data structures
- Each lesson includes **explanation, example code, and exercises** with difficulty ratings and point values
- **Progress tracker** logs completed lessons, exercises, points, and badges per learner
- **Multilingual learner profiles** — supports English, Spanish, Mandarin, Arabic, and more
- Generates a full **progress report** per learner with completion rate and badge status
---
 
## Demo output
 
```
=== Python for Beginners ===
Learn Python from scratch — variables, loops, functions, and data structures. No experience needed.
4 lessons · 120 total points
 
=== FunLearners Progress Report ===
Learner      : Amara Osei
Language     : English
Joined       : 2026-05-21
Badge        : 🥈 Silver Learner
Total Points : 120
Completion   : 100% (4/4 lessons)
 
Completed Lessons:
  ✅ Variables & Data Types (2/2 exercises)
  ✅ Loops & Iteration (2/2 exercises)
  ✅ Functions (2/2 exercises)
  ✅ Lists & Dictionaries (2/2 exercises)
 
=== FunLearners Progress Report ===
Learner      : Carlos Rivera
Language     : Spanish
Joined       : 2026-05-21
Badge        : 🥉 Bronze Learner
Total Points : 90
Completion   : 75% (3/4 lessons)
 
...
 
=== Platform Summary ===
Active learners   : 5
Course completions: 1/5
Avg points earned : 69
```
 
---
 
## How to run
 
```bash
git clone https://github.com/adhimanjagota/funlearners-platform.git
cd funlearners-platform
python main.py
```
 
No external dependencies — pure Python 3.
 
---
 
## Project structure
 
```
funlearners-platform/
├── curriculum.py   # Course, Lesson, Exercise data models and Python curriculum
├── tracker.py      # Learner profiles, progress tracking, badges, reports
├── main.py         # Demo — simulates 5 learners at different stages
└── README.md
```
 
---
 
## Key concepts demonstrated
 
- **Dataclasses** for clean, typed data models
- **Separation of concerns** — curriculum content and progress tracking fully decoupled
- **State tracking** — completed lessons and exercises persisted per learner
- **Multilingual architecture** — language preference stored on learner profile, ready for i18n
- **Gamification** — point system and badge tiers to drive engagement
---
 
## Real-world impact
 
Based on the FunLearners nonprofit, which has delivered coding education to 500+ underserved students across 23 schools with a 70% course completion rate.
 
---
 
## Tech stack
 
Python 3.8+ · Standard library only
 
---
 
## Author
 
Adhiman Jagota — Data Science & Applied Math @ University of Washington Seattle

adhimanj@uw.edu
 

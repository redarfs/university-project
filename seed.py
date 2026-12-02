from app import app
from extensions import db
from models import Department, Announcement

with app.app_context():
    if Department.query.count() == 0:
        depts = [
            Department(name="Computer Science", description="Software engineering, AI, networks and cloud computing."),
            Department(name="Mathematics", description="Pure and applied mathematics, statistics and modeling."),
            Department(name="Physics", description="Fundamental physics, optics and materials science."),
            Department(name="Business Administration", description="Management, marketing and finance programs."),
        ]
        db.session.add_all(depts)

    if Announcement.query.count() == 0:
        anns = [
            Announcement(title="Registration for Spring 2026 is open", content="Students can register for Spring 2026 courses until December 20, 2025 via the student portal."),
            Announcement(title="Cloud Computing guest lecture", content="A guest lecture on cloud architecture will be held on December 10 in Auditorium B."),
            Announcement(title="Library extended hours", content="The main library will remain open until midnight during the exam period."),
        ]
        db.session.add_all(anns)

    db.session.commit()
    print("✅ Seed data inserted.")
from app import app
from extensions import db
from models import Department, Announcement

with app.app_context():
    if Department.query.count() == 0:
        depts = [
            Department(name="Computer Science", description="Department of Computer Science: Software Engineering, Artificial Intelligence, Networks and Systems."),
            Department(name="Mathematics", description="Department of Mathematics: Pure and Applied Mathematics, Statistics and Modeling."),
            Department(name="Physics", description="Department of Physics: Fundamental Physics, Optics and Materials Science."),
            Department(name="Chemistry", description="Department of Chemistry: Organic, Inorganic and Analytical Chemistry."),
        ]
        db.session.add_all(depts)

    if Announcement.query.count() == 0:
        anns = [
            Announcement(
                title="Registration for Academic Year 2026/2027 is Open", 
                content="Registrations for the academic year 2026/2027 will be open from September 1st to September 15th, 2026. Students are requested to check the PROGRES platform for more details."
            ),
            Announcement(
                title="Cloud Computing Guest Lecture", 
                content="The Computer Science Department is organizing a guest lecture on Cloud Architectures and Docker on December 10th, 2026 at the main Auditorium of UMBB."
            ),
            Announcement(
                title="First Semester Exam Schedule", 
                content="The exam schedules for the first semester for all departments are now available on the notice boards and on the faculty website."
            ),
            Announcement(
                title="University Network Maintenance", 
                content="A technical maintenance of the faculty Wi-Fi network will take place on Saturday, December 5th, 2026, from 08:00 AM to 02:00 PM. We apologize for any inconvenience."
            ),
        ]
        db.session.add_all(anns)

    db.session.commit()
    print(" UMBB Seed data inserted successfully.")
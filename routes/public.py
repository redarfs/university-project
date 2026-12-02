from flask import Blueprint, render_template
from models import Department, Announcement

public_bp = Blueprint("public", __name__)

@public_bp.route("/")
def home():
    recent = Announcement.query.order_by(Announcement.created_at.desc()).limit(3).all()
    return render_template("home.html", announcements=recent)

@public_bp.route("/departments")
def departments():
    depts = Department.query.all()
    return render_template("departments.html", departments=depts)

@public_bp.route("/news")
def news():
    all_news = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return render_template("news.html", announcements=all_news)
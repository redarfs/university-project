from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from extensions import db
from models import User, Announcement

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("admin.dashboard"))
        flash("Invalid credentials", "danger")
    return render_template("login.html")

@admin_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("public.home"))

@admin_bp.route("/")
@login_required
def dashboard():
    announcements = Announcement.query.order_by(Announcement.created_at.desc()).all()
    return render_template("admin_dashboard.html", announcements=announcements)

@admin_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_announcement():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")
        if not title or not content:
            flash("All fields are required", "danger")
        else:
            db.session.add(Announcement(title=title, content=content))
            db.session.commit()
            flash("Announcement added", "success")
            return redirect(url_for("admin.dashboard"))
    return render_template("announcement_form.html", action="Add")

@admin_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_announcement(id):
    ann = Announcement.query.get_or_404(id)
    if request.method == "POST":
        ann.title = request.form.get("title")
        ann.content = request.form.get("content")
        db.session.commit()
        flash("Announcement updated", "success")
        return redirect(url_for("admin.dashboard"))
    return render_template("announcement_form.html", action="Edit", announcement=ann)

@admin_bp.route("/delete/<int:id>", methods=["POST"])
@login_required
def delete_announcement(id):
    ann = Announcement.query.get_or_404(id)
    db.session.delete(ann)
    db.session.commit()
    flash("Announcement deleted", "success")
    return redirect(url_for("admin.dashboard"))
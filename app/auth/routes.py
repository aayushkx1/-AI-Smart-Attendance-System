"""
Authentication Routes
"""

from flask import (
    flash,
    redirect,
    render_template,
    url_for,
    request
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    check_password_hash,
    generate_password_hash
)

from app.auth import auth_bp

from app.auth.forms import (
    LoginForm,
    UpdateUsernameForm,
    ChangePasswordForm
)

from app.models.admin import Admin
from app.models import db


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        admin = Admin.query.filter_by(
            username=form.username.data
        ).first()

        if admin and check_password_hash(
            admin.password_hash,
            form.password.data
        ):

            login_user(admin)

            flash("Login successful!", "success")

            return redirect(url_for("main.dashboard"))

        flash("Invalid username or password.", "danger")

    return render_template(
        "auth/login.html",
        form=form
    )


@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged out successfully.", "info")

    return redirect(url_for("auth.login"))


# =====================================================
# SETTINGS
# =====================================================

@auth_bp.route("/settings", methods=["GET", "POST"])
@login_required
def settings():

    username_form = UpdateUsernameForm()
    password_form = ChangePasswordForm()

    # -----------------------------------------
    # UPDATE USERNAME
    # -----------------------------------------

    if request.method == "POST" and "update_username" in request.form:

        if username_form.validate_on_submit():

            new_username = username_form.username.data.strip()

            existing_admin = Admin.query.filter_by(
                username=new_username
            ).first()

            if existing_admin and existing_admin.id != current_user.id:

                flash("Username already exists.", "danger")

            elif new_username == current_user.username:

                flash("This is already your username.", "warning")

            else:

                current_user.username = new_username

                db.session.commit()

                flash("Username updated successfully!", "success")

                return redirect(url_for("auth.settings"))

    # -----------------------------------------
    # CHANGE PASSWORD
    # -----------------------------------------

    if request.method == "POST" and "change_password" in request.form:

        if password_form.validate_on_submit():

            if not check_password_hash(
                current_user.password_hash,
                password_form.current_password.data
            ):

                flash("Current password is incorrect.", "danger")

            else:

                current_user.password_hash = generate_password_hash(
                    password_form.new_password.data
                )

                db.session.commit()

                flash("Password changed successfully!", "success")

                return redirect(url_for("auth.settings"))

    return render_template(
        "auth/settings.html",
        username_form=username_form,
        password_form=password_form
    )
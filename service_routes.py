import json


from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from sqlalchemy import text

from csrf import validate_csrf
from database import get_db
from notify import send_alert
from service_catalog import COMMON_FIELDS, get_service_page


service_pages = Blueprint("service_pages", __name__)


@service_pages.route("/services/<slug>", methods=["GET", "POST"])
def service_detail(slug):
    service = get_service_page(slug)
    if service is None:
        abort(404)

    # The page itself is public so Google can read and index it.
    # Only submitting the enquiry form requires a login.
    if request.method == "POST":
        if session.get("user_id") is None:
            flash("Please log in to send a service enquiry.", "error")
            return redirect(url_for("login", next=request.path))

        validate_csrf()
        fields = COMMON_FIELDS + service["fields"]
        responses = {}
        invalid = False

        for field in fields:
            name = field["name"]
            if field["type"] == "checkboxes":
                value = request.form.getlist(name)
            else:
                value = request.form.get(name, "").strip()

            if field["required"] and not value:
                invalid = True

            options = field.get("options")
            selected = value if isinstance(value, list) else [value]
            if options and any(item and item not in options for item in selected):
                invalid = True

            responses[name] = value

        if invalid:
            flash("Please complete the required fields with valid options.", "error")
            return render_template(
                "service_detail.html",
                service=service,
                common_fields=COMMON_FIELDS,
                service_slug=slug,
                form_data=request.form,
            ), 400

        db = get_db()
        db.execute(
            text("""
                INSERT INTO service_enquiries (user_id, service_slug, responses_json)
                VALUES (:user_id, :service_slug, :responses_json)
            """),
            {
                "user_id": session["user_id"],
                "service_slug": slug,
                "responses_json": json.dumps(responses),
            },
        )
        db.commit()

        # Email the team: who the customer is + every answer they gave.
        user = db.execute(
            text("SELECT full_name, email, phone, country FROM users WHERE id = :user_id"),
            {"user_id": session["user_id"]},
        ).mappings().first()
        answers = []
        for field in fields:
            value = responses.get(field["name"])
            if isinstance(value, list):
                value = ", ".join(value)
            answers.append(f"- {field['label']}: {value or '-'}")
        customer = user or {}
        send_alert(
            f"New service enquiry: {service['title']} ({customer.get('full_name', 'customer')})",
            f"Service: {service['title']}\n\n"
            f"Customer: {customer.get('full_name', '-')}\n"
            f"Email: {customer.get('email', '-')}\n"
            f"Phone: {customer.get('phone') or '-'}\n"
            f"Country: {customer.get('country') or '-'}\n\n"
            "Answers:\n" + "\n".join(answers) + "\n",
        )

        flash("Your service enquiry has been submitted.", "success")
        return redirect(url_for("service_pages.service_detail", slug=slug))

    return render_template(
        "service_detail.html",
        service=service,
        common_fields=COMMON_FIELDS,
        service_slug=slug,
        form_data=request.form,
    )
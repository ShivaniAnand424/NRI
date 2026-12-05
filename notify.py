"""Email alerts to the NRIPMC team.

On Render's free plan SMTP ports are blocked, so use Resend (HTTPS API):
    RESEND_API_KEY     API key from resend.com (starts with re_)
    ALERT_EMAIL_TO     where alerts go (comma-separate several addresses)
    ALERT_EMAIL_FROM   optional; default is Resend's test sender

If RESEND_API_KEY is not set, it falls back to SMTP (works locally / paid hosts):
    SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, SMTP_FROM, ALERT_TO
"""
import json
import logging
import os
import smtplib
import ssl
import threading
import urllib.error
import urllib.request
from email.message import EmailMessage

log = logging.getLogger(__name__)


def _recipients():
    raw = (
        os.environ.get("ALERT_EMAIL_TO")
        or os.environ.get("ALERT_TO")
        or os.environ.get("SMTP_USER", "")
    )
    return [item.strip() for item in raw.split(",") if item.strip()]


def _send_resend(subject, body):
    api_key = os.environ.get("RESEND_API_KEY", "")
    recipients = _recipients()
    if not (api_key and recipients):
        return False

    payload = {
        "from": os.environ.get("ALERT_EMAIL_FROM") or "NRIPMC <onboarding@resend.dev>",
        "to": recipients,
        "subject": " ".join(subject.split()),
        "text": body,
    }
    request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "nripmc-site/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return 200 <= response.status < 300
    except urllib.error.HTTPError as error:
        log.error("Resend rejected the email (%s): %s", error.code,
                  error.read().decode("utf-8", errors="replace"))
    except Exception:
        log.exception("Could not send alert email through Resend")
    return False


def _send_smtp(subject, body):
    host = os.environ.get("SMTP_HOST", "smtp.hostinger.com")
    port = int(os.environ.get("SMTP_PORT", "465"))
    user = os.environ.get("SMTP_USER", "")
    password = os.environ.get("SMTP_PASSWORD", "")
    sender = os.environ.get("SMTP_FROM") or user
    recipients = _recipients()

    if not (user and password and recipients):
        log.warning(
            "Alert email skipped: set RESEND_API_KEY + ALERT_EMAIL_TO "
            "(or SMTP_USER / SMTP_PASSWORD / ALERT_TO)."
        )
        return False

    message = EmailMessage()
    message["Subject"] = " ".join(subject.split())
    message["From"] = sender
    message["To"] = ", ".join(recipients)
    message.set_content(body)

    try:
        context = ssl.create_default_context()
        if port == 465:
            with smtplib.SMTP_SSL(host, port, context=context, timeout=15) as server:
                server.login(user, password)
                server.send_message(message)
        else:
            with smtplib.SMTP(host, port, timeout=15) as server:
                server.starttls(context=context)
                server.login(user, password)
                server.send_message(message)
        return True
    except Exception:
        log.exception("Could not send alert email through SMTP")
        return False


def _send(subject, body):
    try:
        if os.environ.get("RESEND_API_KEY"):
            return _send_resend(subject, body)
        return _send_smtp(subject, body)
    except Exception:
        log.exception("Alert email failed")
        return False


def send_alert(subject, body):
    """Fire and forget: never blocks or breaks the page."""
    threading.Thread(target=_send, args=(subject, body), daemon=True).start()


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    logging.basicConfig(level=logging.INFO)
    ok = _send("NRIPMC test email", "If you can read this, your website email alerts work.")
    print("SENT OK - check your inbox" if ok else "FAILED - see the error above")
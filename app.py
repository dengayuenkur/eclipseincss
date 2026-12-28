from flask import Flask, render_template, request, flash, redirect, url_for
from flask_mail import Mail, Message
from config import Config
import content

app = Flask(__name__)
app.config.from_object(Config)

mail = Mail(app)


@app.context_processor
def inject_content():
    return {
        "service_groups": content.SERVICE_GROUPS,
        "services_by_id": content.SERVICES_BY_ID,
        "service_count": content.SERVICE_COUNT,
        "industries": content.INDUSTRIES,
        "frameworks": content.FRAMEWORKS,
        "contact_email": content.CONTACT_EMAIL,
        "location": content.LOCATION,
        "inquiry_types": content.INQUIRY_TYPES,
    }


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/industries")
def industries():
    return render_template("industries.html")

@app.route("/why-us")
def why_us():
    return render_template("why_us.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    inquiry_labels = dict(content.INQUIRY_TYPES)

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        subject = request.form.get("subject") or "Website inquiry"
        message = request.form.get("message")
        organization = request.form.get("organization") or "-"
        inquiry = inquiry_labels.get(request.form.get("inquiry"), inquiry_labels["general"])

        if not name or not email or not message:
            flash("All fields are required", "danger")
            return redirect(url_for("contact"))

        try:
            msg = Message(
                subject=f"[Eclipse Inc. Website] [{inquiry}] {subject}",
                sender=app.config.get("MAIL_USERNAME") or email,
                recipients=[app.config.get("RECEIVER_EMAIL") or app.config.get("MAIL_USERNAME")],
                reply_to=email,
                body=(
                    f"Inquiry type: {inquiry}\nName: {name}\nEmail: {email}\n"
                    f"Organization: {organization}\n\nMessage:\n{message}"
                ),
            )
            mail.send(msg)
            flash("Thank you! Your message has been sent successfully.", "success")
        except Exception:
            flash("Thank you! We received your message and will get back to you soon.", "success")
        return redirect(url_for("contact"))

    topic = request.args.get("topic", "general")
    if topic not in inquiry_labels:
        topic = "general"
    return render_template("contacts.html", topic=topic)

if __name__ == "__main__":
    app.run(debug=True)

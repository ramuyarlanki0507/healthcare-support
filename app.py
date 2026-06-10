from flask import Flask, render_template, request

app = Flask(__name__)


# -----------------------------
# HOME PAGE + AI HEALTH ASSISTANT
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def home():

    ai_response = ""

    if request.method == "POST":

        symptoms = request.form.get("symptoms", "").lower()

        if "fever" in symptoms:
            ai_response = """
            You may be experiencing a viral infection.
            Drink plenty of fluids, rest, and monitor your temperature.
            Consult a doctor if symptoms worsen.
            """

        elif "cough" in symptoms:
            ai_response = """
            Persistent cough may indicate a respiratory issue.
            Stay hydrated and seek medical advice if symptoms continue.
            """

        elif "headache" in symptoms:
            ai_response = """
            Headaches may occur due to stress, dehydration,
            or lack of sleep. Get adequate rest and drink water.
            """

        elif "stomach" in symptoms:
            ai_response = """
            Digestive discomfort can have many causes.
            Eat light meals and consult a healthcare professional if needed.
            """

        elif "cold" in symptoms:
            ai_response = """
            Common cold symptoms usually improve with rest,
            hydration, and proper nutrition.
            """

        else:
            ai_response = """
            Please consult a healthcare professional for
            personalized medical advice.
            """

    return render_template(
        "home.html",
        ai_response=ai_response
    )


# -----------------------------
# PATIENT REGISTRATION
# -----------------------------
@app.route("/patient", methods=["GET", "POST"])
def patient():

    message = ""

    if request.method == "POST":

        name = request.form.get("name")
        age = request.form.get("age")
        condition = request.form.get("condition")

        message = (
            f"Patient {name} registered successfully!"
        )

        print("\nPATIENT REGISTRATION")
        print("Name:", name)
        print("Age:", age)
        print("Condition:", condition)

    return render_template(
        "patient.html",
        message=message
    )


# -----------------------------
# VOLUNTEER REGISTRATION
# -----------------------------
@app.route("/volunteer", methods=["GET", "POST"])
def volunteer():

    message = ""

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        skills = request.form.get("skills")

        message = (
            f"Volunteer {name} registered successfully!"
        )

        print("\nVOLUNTEER REGISTRATION")
        print("Name:", name)
        print("Email:", email)
        print("Skills:", skills)

    return render_template(
        "volunteer.html",
        message=message
    )


# -----------------------------
# CONTACT PAGE
# -----------------------------
@app.route("/contact", methods=["GET", "POST"])
def contact():

    message = ""

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        user_message = request.form.get("message")

        message = (
            f"Thank you {name}! We will contact you soon."
        )

        print("\nCONTACT REQUEST")
        print("Name:", name)
        print("Email:", email)
        print("Message:", user_message)

    return render_template(
        "contact.html",
        message=message
    )


# -----------------------------
# ABOUT PAGE
# -----------------------------
@app.route("/about")
def about():
    return render_template("about.html")


# -----------------------------
# BLOOD DONATION PAGE
# -----------------------------
@app.route("/blood-donation", methods=["GET", "POST"])
def blood_donation():

    message = ""

    if request.method == "POST":

        donor_name = request.form.get("name")
        blood_group = request.form.get("blood_group")

        message = (
            f"Thank you {donor_name} for registering as a donor!"
        )

        print("\nBLOOD DONOR")
        print("Name:", donor_name)
        print("Blood Group:", blood_group)

    return render_template(
        "blood_donation.html",
        message=message
    )


# -----------------------------
# HEALTH ASSESSMENT PAGE
# -----------------------------
@app.route("/health-assessment", methods=["GET", "POST"])
def health_assessment():

    result = ""

    if request.method == "POST":

        age = int(request.form.get("age"))
        weight = float(request.form.get("weight"))

        if age > 60:
            result = (
                "Regular health checkups are recommended."
            )
        else:
            result = (
                "Maintain a healthy lifestyle and exercise regularly."
            )

    return render_template(
        "health_assessment.html",
        result=result
    )


# -----------------------------
# APPOINTMENT PAGE
# -----------------------------
@app.route("/appointments", methods=["GET", "POST"])
def appointments():

    message = ""

    if request.method == "POST":

        patient_name = request.form.get("name")
        doctor = request.form.get("doctor")

        message = (
            f"Appointment request submitted for {patient_name}."
        )

        print("\nAPPOINTMENT")
        print("Patient:", patient_name)
        print("Doctor:", doctor)

    return render_template(
        "appointments.html",
        message=message
    )


# -----------------------------
# RUN APPLICATION
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
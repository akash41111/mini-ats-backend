from extensions import db

class Resume(db.Model):

    __tablename__ = "resumes"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    file_url = db.Column(db.String(500))

    uploaded_at = db.Column(db.DateTime)
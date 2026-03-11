# from flask import Blueprint

# resume_bp = Blueprint("resume", __name__)

# @resume_bp.route("/resume-test")
# def resume_test():
#     return {"message": "Resume route working"}

from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

resume_bp = Blueprint("resume", __name__, url_prefix="/resume")


@resume_bp.route("/my-resumes", methods=["GET"])
@jwt_required()
def my_resumes():

    user_id = get_jwt_identity()

    return jsonify({
        "message": "Protected route working",
        "user_id": user_id
    })
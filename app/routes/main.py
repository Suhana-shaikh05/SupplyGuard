
import os
import uuid

from flask import (
    Blueprint,
    render_template,
    request,
    current_app,
    send_from_directory,
    abort,
    session
)

from werkzeug.utils import secure_filename

from app.database import (
    save_scan,
    get_dashboard_stats,
    assign_old_scans_to_user
)

from app.routes.auth import login_required

from app.services.security_scanner import scan_project

from app.services.security_report import generate_security_report

from app.services.attack_simulator.attack_manager import (
    run_all_simulations
)

from app.services.sbom_generator import generate_sbom
from app.services.sbom_validator import validate_sbom

from app.services.integrity_checker import (
    calculate_file_hash,
    compare_file_integrity
)


main = Blueprint("main", __name__)
# ==========================================
# PROGRESSIVE WEB APP (PWA)
# ==========================================

@main.route("/service-worker.js")
def service_worker():
    return send_from_directory(
        current_app.static_folder,
        "service-worker.js",
        mimetype="application/javascript"
    )


# ==========================================


# ==========================================
# FOLDER PATHS
# ==========================================

def get_upload_folder():

    folder = os.path.abspath(
        os.path.join(
            current_app.root_path,
            "..",
            "uploads"
        )
    )

    os.makedirs(folder, exist_ok=True)

    return folder


def get_reports_folder():

    folder = os.path.abspath(
        os.path.join(
            current_app.root_path,
            "..",
            "reports"
        )
    )

    os.makedirs(folder, exist_ok=True)

    return folder


# ==========================================
# DASHBOARD
# ==========================================

@main.route("/")
@login_required
def home():

    user_id = session["user_id"]

    assign_old_scans_to_user(
        current_app,
        user_id
    )

    dashboard_data = get_dashboard_stats(
        current_app,
        user_id
    )

    return render_template(
        "index.html",
        stats=dashboard_data,
        recent_scans=dashboard_data["recent_scans"]
    )


# ==========================================
# DEPENDENCY SCANNER
# ==========================================

@main.route("/scanner", methods=["GET", "POST"])
@login_required
def scanner():

    if request.method == "POST":

        uploaded_file = request.files.get(
            "requirements_file"
        )

        if not uploaded_file or uploaded_file.filename == "":
            return render_template(
                "scanner.html",
                error="Please select a requirements.txt file."
            )

        original_name = secure_filename(
            uploaded_file.filename
        )

        if not original_name.lower().endswith(".txt"):
            return render_template(
                "scanner.html",
                error="Only .txt files are allowed."
            )

        saved_name = str(uuid.uuid4()) + "_" + original_name

        file_path = os.path.join(
            get_upload_folder(),
            saved_name
        )

        try:

            uploaded_file.save(file_path)

            scan_results = scan_project(file_path)

            save_scan(
                current_app,
                session["user_id"],
                original_name,
                scan_results
            )

            return render_template(
                "scanner.html",
                results=scan_results,
                filename=original_name
            )

        except Exception:

            current_app.logger.exception(
                "Dependency scanning failed."
            )

            return render_template(
                "scanner.html",
                error="Security scanning failed. Please check the uploaded file."
            )

        finally:

            if os.path.exists(file_path):
                os.remove(file_path)

    return render_template("scanner.html")


# ==========================================
# ATTACK SIMULATOR
# ==========================================

@main.route("/attack-simulator")
@login_required
def attack_simulator():

    report = run_all_simulations()

    return render_template(
        "attack_simulator.html",
        report=report
    )


# ==========================================
# UNIFIED SECURITY REPORT
# ==========================================

@main.route("/security-report", methods=["GET", "POST"])
@login_required
def security_report():

    if request.method == "POST":

        uploaded_file = request.files.get(
            "requirements_file"
        )

        if not uploaded_file or uploaded_file.filename == "":
            return render_template(
                "security_report.html",
                error="Please select a requirements.txt file."
            )

        original_name = secure_filename(
            uploaded_file.filename
        )

        if not original_name.lower().endswith(".txt"):
            return render_template(
                "security_report.html",
                error="Only .txt files are allowed."
            )

        saved_name = str(uuid.uuid4()) + "_" + original_name

        file_path = os.path.join(
            get_upload_folder(),
            saved_name
        )

        try:

            uploaded_file.save(file_path)

            # Run dependency security scan.
            scanner_results = scan_project(file_path)

            # Run predefined attack simulations separately.
            attack_results = run_all_simulations()

            # Combine both results.
            report = generate_security_report(
                scanner_results,
                attack_results
            )

            return render_template(
                "security_report.html",
                report=report,
                filename=original_name
            )

        except Exception:

            current_app.logger.exception(
                "Security report generation failed."
            )

            return render_template(
                "security_report.html",
                error="Security report generation failed. Please try again."
            )

        finally:

            if os.path.exists(file_path):
                os.remove(file_path)

    return render_template("security_report.html")


# ==========================================
# SBOM MANAGER
# ==========================================

@main.route("/sbom", methods=["GET", "POST"])
@login_required
def sbom():

    if request.method == "POST":

        action = request.form.get("action")
        uploaded_file = request.files.get("sbom_file")

        if not uploaded_file or uploaded_file.filename == "":
            return render_template(
                "sbom.html",
                error="Please select a file."
            )

        original_name = secure_filename(
            uploaded_file.filename
        )

        if not original_name:
            return render_template(
                "sbom.html",
                error="Invalid filename."
            )

        # GENERATE SBOM

        if action == "generate":

            if not original_name.lower().endswith(".txt"):
                return render_template(
                    "sbom.html",
                    error="Please upload a .txt requirements file."
                )

            saved_name = str(uuid.uuid4()) + "_" + original_name

            file_path = os.path.join(
                get_upload_folder(),
                saved_name
            )

            try:

                uploaded_file.save(file_path)

                output_name = (
                    "supplyguard_sbom_"
                    + str(uuid.uuid4())
                    + ".json"
                )

                output_path = os.path.join(
                    get_reports_folder(),
                    output_name
                )

                generation = generate_sbom(
                    file_path,
                    output_path
                )

                validation = validate_sbom(output_path)

                return render_template(
                    "sbom.html",
                    generation=generation,
                    validation=validation,
                    output_name=output_name
                )

            except Exception:

                current_app.logger.exception(
                    "SBOM generation failed."
                )

                return render_template(
                    "sbom.html",
                    error="SBOM generation failed. Please check the uploaded file."
                )

            finally:

                if os.path.exists(file_path):
                    os.remove(file_path)

        # VALIDATE SBOM

        elif action == "validate":

            if not original_name.lower().endswith(".json"):
                return render_template(
                    "sbom.html",
                    error="Please upload a .json SBOM file."
                )

            saved_name = str(uuid.uuid4()) + "_" + original_name

            file_path = os.path.join(
                get_upload_folder(),
                saved_name
            )

            try:

                uploaded_file.save(file_path)

                validation = validate_sbom(file_path)

                return render_template(
                    "sbom.html",
                    validation=validation,
                    filename=original_name
                )

            except Exception:

                current_app.logger.exception(
                    "SBOM validation failed."
                )

                return render_template(
                    "sbom.html",
                    error="SBOM validation failed. Please check the file."
                )

            finally:

                if os.path.exists(file_path):
                    os.remove(file_path)

        return render_template(
            "sbom.html",
            error="Invalid action selected."
        )

    return render_template("sbom.html")


# ==========================================
# DOWNLOAD GENERATED SBOM
# ==========================================

@main.route("/download-sbom/<filename>")
@login_required
def download_sbom(filename):

    if (
        not filename.startswith("supplyguard_sbom_")
        or not filename.endswith(".json")
        or secure_filename(filename) != filename
    ):
        abort(404)

    reports_folder = get_reports_folder()

    file_path = os.path.join(
        reports_folder,
        filename
    )

    if not os.path.isfile(file_path):
        abort(404)

    return send_from_directory(
        reports_folder,
        filename,
        as_attachment=True,
        download_name=filename,
        mimetype="application/json"
    )


# ==========================================
# FILE INTEGRITY CHECKER
# ==========================================

@main.route("/integrity", methods=["GET", "POST"])
@login_required
def integrity():

    if request.method == "POST":

        original_file = request.files.get("original_file")
        current_file = request.files.get("current_file")

        if (
            not original_file
            or not current_file
            or original_file.filename == ""
            or current_file.filename == ""
        ):
            return render_template(
                "integrity.html",
                error="Please select both files."
            )

        original_path = os.path.join(
            get_upload_folder(),
            str(uuid.uuid4()) + "_original"
        )

        current_path = os.path.join(
            get_upload_folder(),
            str(uuid.uuid4()) + "_current"
        )

        try:

            original_file.save(original_path)
            current_file.save(current_path)

            original_hash = calculate_file_hash(
                original_path
            )

            current_hash = calculate_file_hash(
                current_path
            )

            comparison = compare_file_integrity(
                original_hash,
                current_hash
            )

            return render_template(
                "integrity.html",
                original_hash=original_hash,
                current_hash=current_hash,
                comparison=comparison
            )

        except Exception:

            current_app.logger.exception(
                "File integrity comparison failed."
            )

            return render_template(
                "integrity.html",
                error="File comparison failed. Please try again."
            )

        finally:

            for path in [original_path, current_path]:

                if os.path.exists(path):
                    os.remove(path)

    return render_template("integrity.html")

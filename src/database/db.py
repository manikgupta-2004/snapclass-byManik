from src.database.config import supabase
import bcrypt


def format_db_error(err: Exception) -> str:
    """Return a clear, user-friendly message for Supabase/Postgres errors."""
    msg = str(err)
    if "42501" in msg or "permission denied" in msg.lower():
        return (
            "Database permission denied (Postgres 42501). "
            "Your Supabase project needs table privileges or RLS policies granted for the `anon` role "
            "(e.g., `GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO anon;`)."
        )
    return msg


def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()


def check_pass(pwd, hashed):
    return bcrypt.checkpw(pwd.encode(), hashed.encode())


def check_teacher_exists(username):
    # Check for unique username, returns True when username is already taken
    response = supabase.table("teachers").select("username").eq("username", username).execute()
    return len(response.data) > 0


def create_teacher(username, password, name):
    data = {"username": username, "password": hash_pass(password), "name": name}
    response = supabase.table("teachers").insert(data).execute()
    return response.data


def teacher_login(username, password):
    response = supabase.table("teachers").select("*").eq("username", username).execute()
    if response.data:
        teacher = response.data[0]
        if check_pass(password, teacher["password"]):
            return teacher
    return None


def update_teacher_profile(teacher_id, new_name=None, new_password=None):
    updates = {}
    if new_name is not None and new_name.strip():
        updates["name"] = new_name.strip()
    if new_password:
        updates["password"] = hash_pass(new_password)
    if not updates:
        return None
    response = supabase.table("teachers").update(updates).eq("teacher_id", teacher_id).execute()
    return response.data[0] if response.data else None


def transfer_subject_to_teacher(subject_id, new_teacher_username):
    clean_username = (new_teacher_username or "").strip()
    if not clean_username:
        raise ValueError("Please enter the new teacher's username.")
    res = supabase.table("teachers").select("*").eq("username", clean_username).execute()
    if not res.data:
        raise ValueError(f"Teacher username '{clean_username}' not found.")
    target_teacher = res.data[0]
    supabase.table("subjects").update({"teacher_id": target_teacher["teacher_id"]}).eq("subject_id", subject_id).execute()
    return target_teacher


def delete_teacher_account(teacher_id):
    # Remove teacher's subjects first so subject codes are freed cleanly (cascades enrollments/logs)
    supabase.table("subjects").delete().eq("teacher_id", teacher_id).execute()
    response = supabase.table("teachers").delete().eq("teacher_id", teacher_id).execute()
    return response.data


def get_all_students():
    response = supabase.table("students").select("*").execute()
    return response.data


def create_student(new_name, face_embedding=None, voice_embedding=None, pin=None):
    data = {
        "name": new_name,
        "face_embedding": face_embedding,
        "voice_embedding": voice_embedding,
        "pin_hash": hash_pass(pin) if pin else None,
    }
    response = supabase.table("students").insert(data).execute()
    return response.data


def verify_student_pin(student, pin: str) -> bool:
    pin_hash = (student or {}).get("pin_hash")
    if not pin_hash:
        return True
    if not pin:
        return False
    return check_pass(pin, pin_hash)


def student_login_by_name_or_id(identifier: str, pin: str):
    """Authenticate a student using Name or Student ID plus their 4-digit PIN."""
    ident = (identifier or "").strip()
    clean_pin = (pin or "").strip()
    if not ident:
        return None, "Please enter your name or Student ID."
    if len(clean_pin) != 4 or not clean_pin.isdigit():
        return None, "Please enter a valid 4-digit PIN."

    stripped_id = ident.lstrip("#").strip()
    if stripped_id.isdigit():
        res = supabase.table("students").select("*").eq("student_id", int(stripped_id)).execute()
        if not res.data:
            return None, "No student found with that ID."
        stu = res.data[0]
        if not stu.get("pin_hash"):
            return None, "No PIN is set on this profile yet. Log in with FaceID first and set a PIN in Face & Voice."
        if verify_student_pin(stu, clean_pin):
            return stu, ""
        return None, "Incorrect Student ID or PIN."

    res = supabase.table("students").select("*").ilike("name", _escape_like(ident)).execute()
    rows = res.data or []
    if not rows:
        return None, "No student found with that name."

    rows_with_pin = [s for s in rows if s.get("pin_hash")]
    if not rows_with_pin:
        return None, "No PIN is set on this profile yet. Log in with FaceID first and set a PIN in Face & Voice."

    matches = [s for s in rows_with_pin if verify_student_pin(s, clean_pin)]
    if len(matches) == 1:
        return matches[0], ""
    if len(matches) > 1:
        return None, "Multiple students share that name and PIN. Please log in using your Student ID (e.g. #12)."
    return None, "Incorrect name or PIN."


def update_student_biometrics(student_id, face_embedding=None, voice_embedding=None, pin=None):
    updates = {}
    if face_embedding is not None:
        updates["face_embedding"] = face_embedding
    if voice_embedding is not None:
        updates["voice_embedding"] = voice_embedding
    if pin:
        updates["pin_hash"] = hash_pass(pin)
    if not updates:
        return None
    response = supabase.table("students").update(updates).eq("student_id", student_id).execute()
    return response.data[0] if response.data else None


def _escape_like(value: str) -> str:
    return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def create_subject(subject_code, name, section, teacher_id):
    clean_code = (subject_code or "").strip().upper()
    if get_subject_by_code(clean_code):
        raise ValueError(f"Subject code '{clean_code}' already exists. Please use a unique code.")
    data = {"subject_code": clean_code, "name": name, "section": section, "teacher_id": teacher_id}
    response = supabase.table("subjects").insert(data).execute()
    return response.data


def get_teacher_subjects(teacher_id):
    response = (
        supabase.table("subjects")
        .select("*, subject_students(count), attendance_logs(timestamp)")
        .eq("teacher_id", teacher_id)
        .execute()
    )
    subjects = response.data or []

    for sub in subjects:
        sub_students = sub.get("subject_students") or []
        sub["total_students"] = sub_students[0].get("count", 0) if sub_students else 0
        attendance = sub.get("attendance_logs") or []
        unique_sessions = len({log["timestamp"] for log in attendance if log.get("timestamp")})
        sub["total_classes"] = unique_sessions

        sub.pop("subject_students", None)
        sub.pop("attendance_logs", None)

    return subjects


def get_subject_by_code(subject_code):
    clean_code = (subject_code or "").strip()
    if not clean_code:
        return None
    response = (
        supabase.table("subjects")
        .select("subject_id, name, subject_code")
        .ilike("subject_code", _escape_like(clean_code))
        .execute()
    )
    return response.data[0] if response.data else None


def is_student_enrolled(student_id, subject_id):
    response = (
        supabase.table("subject_students")
        .select("*")
        .eq("subject_id", subject_id)
        .eq("student_id", student_id)
        .execute()
    )
    return bool(response.data)


def get_enrolled_students_for_subject(subject_id):
    response = (
        supabase.table("subject_students")
        .select("*, students(*)")
        .eq("subject_id", subject_id)
        .execute()
    )
    return response.data or []


def enroll_student_to_subject(student_id, subject_id):
    data = {"student_id": student_id, "subject_id": subject_id}
    response = supabase.table("subject_students").insert(data).execute()
    return response.data


def unenroll_student_to_subject(student_id, subject_id):
    response = (
        supabase.table("subject_students")
        .delete()
        .eq("student_id", student_id)
        .eq("subject_id", subject_id)
        .execute()
    )
    return response.data


def get_student_subjects(student_id):
    response = supabase.table("subject_students").select("*, subjects(*)").eq("student_id", student_id).execute()
    return response.data or []


def get_student_attendance(student_id):
    response = supabase.table("attendance_logs").select("*, subjects(*)").eq("student_id", student_id).execute()
    return response.data or []


def create_attendance(logs):
    response = supabase.table("attendance_logs").insert(logs).execute()
    return response.data


def get_attendance_for_teacher(teacher_id):
    response = (
        supabase.table("attendance_logs")
        .select("*, subjects!inner(*), students(student_id, name)")
        .eq("subjects.teacher_id", teacher_id)
        .execute()
    )
    return response.data or []

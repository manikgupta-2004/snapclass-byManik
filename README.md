# SnapClass — Faster AI Attendance

SnapClass is a Streamlit-based classroom attendance web application that automates roll call using **Face Recognition (`dlib` + `scikit-learn`)** and **Voice Recognition (`resemblyzer` + `librosa`)**, backed by **Supabase (PostgreSQL)**.

**Landing Page:** https://snapclass-landing-page-bymanik.vercel.app  
**Live App:** https://snapclass-bymanik.streamlit.app

---

## Overview

### Home Portal
![SnapClass Home Portal](assets/home.png)

### Teacher Registration & Portal
![Teacher Registration](assets/teacher_register.png)

### Student Registration (FaceID, 4-Digit PIN & Optional Voice)
![Student Registration](assets/student_register.png)

---

## Features

### Teacher Portal
- **Password Authentication & Account Settings**: Register and log in with `bcrypt`-hashed passwords, update your display name or password, transfer a subject to another teacher account, or delete your account cleanly.
- **Subject Management**: Create courses with unique uppercase codes (`subject_code`, `name`, `section`), view/remove enrolled students (`View Students`), check student/session stats, and share enrollment links & QR codes (`segno`) via `?join-code=<code>`.
- **AI Face Attendance**: Capture classroom snapshots via camera or upload multiple photos, run face detection and 128-D `dlib` face-embedding classification scoped only to students enrolled in the selected subject, manually tick/untick any student before saving, and save attendance logs.
- **AI Voice Attendance**: Record classroom audio (`st.audio_input`), segment speech with `librosa.effects.split`, match speakers against enrolled student voice embeddings (`resemblyzer` cosine similarity), manually adjust Present/Absent checkboxes if needed, and save attendance logs.
- **Attendance Records & CSV Export**: Filter records by subject, inspect student-by-student Present/Absent details for any class session, and download session or full attendance sheets as CSV files.

### Student Portal
- **FaceID + Name & 4-Digit PIN Login & Registration**: Choose **Use Camera**, **Upload Photo**, or **Name & PIN** (camera never opens automatically until clicked), verify your face + 4-digit PIN or sign in directly with your Name/Student ID + 4-digit PIN—or register a new profile with Name, Face Photo, 4-digit PIN, and optional voice enrollment.
- **Profile Management (`Face & Voice`)**: Add or update face photos (via camera or upload), voice samples, and your 4-digit PIN anytime directly from the Student Dashboard.
- **Subject Enrollment & Attendance Tracking**: Join courses by subject code (case-insensitive) or automatically via QR code / invite link (`?join-code=<code>`), unenroll from courses, and track attended classes, attendance percentage, and low-attendance warnings (< 75%) per subject and overall.

---

## Project Structure

```text
snapclass/
├── .streamlit/
│   ├── config.toml                  # Light theme & SnapClass brand palette
│   └── secrets.toml                 # Local Supabase credentials (ignored by Git)
├── assets/                          # README overview screenshots
├── app.py                           # App entrypoint & query-param auto-enroll routing
├── requirements.txt                 # Python dependencies
├── README.md
└── src/
    ├── components/
    │   ├── dialog_add_photo.py      # Camera / multi-photo upload dialog
    │   ├── dialog_attendance_results.py
    │   ├── dialog_auto_enroll.py    # QR / ?join-code quick enrollment dialog
    │   ├── dialog_create_subject.py
    │   ├── dialog_enroll.py
    │   ├── dialog_share_subject.py  # Invite link & QR code generator
    │   ├── dialog_subject_students.py # View & remove enrolled students
    │   ├── dialog_teacher_settings.py # Update profile, transfer subject, delete account
    │   ├── dialog_update_biometrics.py # Student Face & Voice profile update
    │   ├── dialog_voice_attendance.py
    │   ├── footer.py
    │   ├── header.py
    │   ├── photo_picker.py          # Click-to-open Camera or Upload Photo widget
    │   └── subject_card.py
    ├── database/
    │   ├── config.py                # Supabase client initialization
    │   └── db.py                    # Database CRUD helpers & error formatting
    ├── pipelines/
    │   ├── face_pipeline.py         # dlib face embeddings & SVC classifier
    │   └── voice_pipeline.py        # Resemblyzer voice embeddings & speaker matching
    ├── screens/
    │   ├── home_screen.py           # Student / Teacher portal landing screen
    │   ├── student_screen.py        # FaceID login, registration & student dashboard
    │   └── teacher_screen.py        # Teacher auth, AI attendance, subjects & records
    └── ui/
        └── base_layout.py           # Custom CSS styling & typography
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/manikgupta-2004/snapclass-byManik.git
cd snapclass-byManik
```

### 2. Create a virtual environment and install dependencies
```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Supabase Secrets
Create `.streamlit/secrets.toml` with your Supabase project URL and API key:
```toml
SUPABASE_URL = "https://your-project-id.supabase.co"
SUPABASE_KEY = "your-supabase-anon-or-publishable-key"
```

### 4. Supabase Database Tables
Ensure your Supabase `public` schema contains the following tables (with appropriate RLS policies or role privileges for the `anon` key):
- `teachers` (`teacher_id`, `username`, `password`, `name`)
- `students` (`student_id`, `name`, `face_embedding`, `voice_embedding`, `pin_hash`)
- `subjects` (`subject_id`, `subject_code`, `name`, `section`, `teacher_id`)
- `subject_students` (`student_id`, `subject_id`)
- `attendance_logs` (`student_id`, `subject_id`, `timestamp`, `is_present`)

### 5. Run the App
```bash
streamlit run app.py
```

---

## Tech Stack
- **Frontend**: Streamlit
- **Face Recognition**: `dlib-bin`, `face_recognition_models`, `scikit-learn`, `Pillow`, `NumPy`
- **Voice Recognition**: `Resemblyzer`, `librosa`, `soundfile`
- **Database & Auth**: Supabase (`supabase`), `bcrypt`
- **QR Codes & Data**: `segno`, `pandas`

import io
import time

import numpy as np
import streamlit as st
from PIL import Image, ImageOps

from src.components.photo_picker import photo_picker
from src.database.db import format_db_error, update_student_biometrics
from src.pipelines.face_pipeline import get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding


@st.dialog("Update Face, Voice & PIN")
def update_biometrics_dialog():
    student = st.session_state.student_data
    student_id = student["student_id"]

    has_face = bool(student.get("face_embedding"))
    has_voice = bool(student.get("voice_embedding"))
    has_pin = bool(student.get("pin_hash"))

    s1, s2, s3 = st.columns(3)
    with s1:
        st.info(f"Face: {'✅ Saved' if has_face else '❌ Not set'}")
    with s2:
        st.info(f"Voice: {'✅ Saved' if has_voice else '❌ Not set'}")
    with s3:
        st.info(f"PIN: {'✅ Set' if has_pin else '❌ Not set'}")

    st.write("Update your face photo, voice sample, or 4-digit login PIN.")

    new_photo_bytes = photo_picker(
        "update_bio",
        camera_label="Update Face Photo (optional)",
        upload_label="Upload new Face Photo (optional)",
        in_fragment=True,
    )
    new_audio = st.audio_input("Add or Update Voice (optional)", key="update_voice_audio")
    new_pin = st.text_input(
        "Set / Change 4-digit PIN (optional)",
        type="password",
        max_chars=4,
        placeholder="4 digits (e.g. 1234)",
        key="update_bio_pin",
    )

    if st.button("Save Changes", type="primary", width="stretch", key="save_student_bio_btn"):
        clean_pin = (new_pin or "").strip()
        if clean_pin and (len(clean_pin) != 4 or not clean_pin.isdigit()):
            st.warning("PIN must be exactly 4 digits (0-9).")
            return

        if new_photo_bytes is None and new_audio is None and not clean_pin:
            st.warning("Please take/upload a photo, record your voice, or enter a new 4-digit PIN.")
            return

        face_emb = None
        voice_emb = None

        if new_photo_bytes is not None:
            img = np.array(
                ImageOps.exif_transpose(Image.open(io.BytesIO(new_photo_bytes))).convert("RGB")
            )
            encodings = get_face_embeddings(img)
            if len(encodings) == 0:
                st.warning("No face found in the photo. Please try again with good lighting.")
                return
            if len(encodings) > 1:
                st.warning("Multiple faces found. Please take a photo with only you in frame.")
                return
            face_emb = encodings[0].tolist()

        if new_audio is not None:
            voice_emb = get_voice_embedding(new_audio.getvalue())
            if voice_emb is None:
                return

        try:
            with st.spinner("Saving your profile..."):
                updated = update_student_biometrics(
                    student_id,
                    face_embedding=face_emb,
                    voice_embedding=voice_emb,
                    pin=clean_pin if clean_pin else None,
                )
            if updated:
                st.session_state.student_data = updated
                st.session_state.pop("update_bio_photo_mode", None)
                if face_emb is not None:
                    train_classifier()
                st.toast("Profile updated!")
                time.sleep(0.8)
                st.rerun()
            else:
                st.error("Could not find your student record to update.")
        except Exception as e:
            st.error(f"Update failed: {format_db_error(e)}")

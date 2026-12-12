import streamlit as st


def photo_picker(
    prefix: str,
    camera_label: str = "Position your face in the center",
    upload_label: str = "Upload a clear photo of your face",
    in_fragment: bool = False,
):
    """Let user pick Camera or Upload without opening the webcam automatically."""
    mode_key = f"{prefix}_photo_mode"
    mode = st.session_state.get(mode_key)
    rerun_scope = "fragment" if in_fragment else "app"

    with st.container(key=f"photo_picker_box_{prefix}"):
        c1, c2 = st.columns(2)
        with c1:
            cam_type = "primary" if mode == "camera" else "tertiary"
            if st.button(
                "Use Camera",
                type=cam_type,
                width="stretch",
                key=f"{prefix}_choose_cam",
                icon=":material/photo_camera:",
            ):
                if mode != "camera":
                    st.session_state[mode_key] = "camera"
                    st.rerun(scope=rerun_scope)
        with c2:
            up_type = "primary" if mode == "upload" else "tertiary"
            if st.button(
                "Upload Photo",
                type=up_type,
                width="stretch",
                key=f"{prefix}_choose_upload",
                icon=":material/upload:",
            ):
                if mode != "upload":
                    st.session_state[mode_key] = "upload"
                    st.rerun(scope=rerun_scope)

    if mode == "camera":
        cam_photo = st.camera_input(camera_label, key=f"{prefix}_cam_input")
        return cam_photo.getvalue() if cam_photo is not None else None

    if mode == "upload":
        uploaded = st.file_uploader(
            upload_label,
            type=["jpg", "jpeg", "png"],
            key=f"{prefix}_upload_input",
        )
        return uploaded.getvalue() if uploaded is not None else None

    st.caption("Choose **Use Camera** or **Upload Photo** above (camera stays off until you click it).")
    return None

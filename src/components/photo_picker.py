import streamlit as st


def photo_picker(
    prefix: str,
    camera_label: str = "Position your face in the center",
    upload_label: str = "Upload a clear photo of your face",
    in_fragment: bool = False,
    extra_option=None,
):
    """Let user pick Camera or Upload (plus optional 3rd mode) without opening webcam automatically."""
    mode_key = f"{prefix}_photo_mode"
    mode = st.session_state.get(mode_key)
    rerun_scope = "fragment" if in_fragment else "app"

    with st.container(key=f"photo_picker_box_{prefix}"):
        cols = st.columns(3 if extra_option else 2)
        with cols[0]:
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
        with cols[1]:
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
        if extra_option:
            opt_mode, opt_label, opt_icon = extra_option
            with cols[2]:
                opt_type = "primary" if mode == opt_mode else "tertiary"
                if st.button(
                    opt_label,
                    type=opt_type,
                    width="stretch",
                    key=f"{prefix}_choose_{opt_mode}",
                    icon=opt_icon,
                ):
                    if mode != opt_mode:
                        st.session_state[mode_key] = opt_mode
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

    if extra_option and mode == extra_option[0]:
        return None

    hint = (
        "Choose **Use Camera**, **Upload Photo**, or **"
        + extra_option[1]
        + "** above (camera stays off until you click it)."
        if extra_option
        else "Choose **Use Camera** or **Upload Photo** above (camera stays off until you click it)."
    )
    st.caption(hint)
    return None

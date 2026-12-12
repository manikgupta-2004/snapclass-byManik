import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                    color: #111827 !important;
                }

                /* Widget labels & dashboard text over #E0E3FF */
                .stApp [data-testid="stWidgetLabel"] label,
                .stApp [data-testid="stWidgetLabel"] p,
                .stApp [data-testid="stSubheader"] {
                    color: #111827 !important;
                }

                /* White background and black text for writing/input areas */
                .stApp div[data-baseweb="input"],
                .stApp div[data-baseweb="base-input"],
                .stApp div[data-baseweb="textarea"],
                .stApp div[data-baseweb="select"] > div {
                    background-color: #FFFFFF !important;
                    border: 1.5px solid #C7CCF5 !important;
                    border-radius: 1rem !important;
                }

                .stApp div[data-baseweb="input"] input,
                .stApp div[data-baseweb="base-input"] input,
                .stApp div[data-baseweb="textarea"] textarea,
                .stApp div[data-baseweb="select"] span,
                .stApp div[data-baseweb="select"] input {
                    background-color: #FFFFFF !important;
                    color: #111827 !important;
                    -webkit-text-fill-color: #111827 !important;
                    caret-color: #111827 !important;
                }

                .stApp div[data-baseweb="input"] input::placeholder,
                .stApp div[data-baseweb="base-input"] input::placeholder,
                .stApp div[data-baseweb="textarea"] textarea::placeholder {
                    color: #6B7280 !important;
                    -webkit-text-fill-color: #6B7280 !important;
                    opacity: 1 !important;
                }

                /* Keep password eye toggle compact and offset "Press Enter to apply" to the left */
                .stApp [data-testid="stTextInputRootElement"] button {
                    padding: 6px 12px !important;
                    margin-right: 4px !important;
                    border-radius: 0.75rem !important;
                    min-height: 0 !important;
                    transform: none !important;
                }

                .stApp [data-testid="stTextInput"]:has(button[aria-label*="password" i]) div:has(> [data-testid="InputInstructions"]) {
                    right: 4.25rem !important;
                }

                .stApp [data-testid="InputInstructions"] {
                    color: #6B7280 !important;
                    padding-right: 0.35rem !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
            
            .block-container {
                padding-top:1.5rem !important;    
            }
            
            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 !important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
                color: #1F1F2E;
            }

            h2.snapclass-brand-title {
                color: #5865F2 !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform: scale(1.05);
            }

            /* Photo picker clean white card buttons (Use Camera / Upload Photo) */
            .stApp [class*="st-key-photo_picker_box_"] button[kind="tertiary"] {
                background-color: #FFFFFF !important;
                color: #111827 !important;
                border: 1.5px solid #5865F2 !important;
            }

            .stApp [class*="st-key-photo_picker_box_"] button[kind="tertiary"] p,
            .stApp [class*="st-key-photo_picker_box_"] button[kind="tertiary"] span {
                color: #111827 !important;
            }

            .stApp [class*="st-key-photo_picker_box_"] button[kind="tertiary"]:hover {
                background-color: #EEF0FF !important;
            }

            
        </style>  

                """
            ,unsafe_allow_html=True)
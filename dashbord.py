import streamlit as st
import base64
import time
import streamlit_persist_session
#-----------------------------------------------------------------------------------
st.set_page_config(page_title='goalix',page_icon='📊',layout='wide')
if not st.session_state.get("user"):
   st.switch_page("pages/authr.py")
   st.stop()



def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

#-----------------------------------------------------------------------------------

local_css("assets/style.css")
def bak(bin_file):
    with open(bin_file,'rb')as f:
        data=f.read()
        return base64.b64encode(data).decode()
    
bok=bak('sort.jpg')
di=bak('test.jpg')
page_bg_img = f"""
<style>
[data-testid="stAppViewContainer"] {{
    background-image: url("data:image/gif;base64,{bok}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
    [data-testid="stHeader"] {{
    background-color: rgba(0,0,0,0) !important;
    background: transparent !important;
}}
}}
</style>
"""
vol,vol2,vol3=st.columns([1,1,1])
with vol2:
    st.image('ter.png')
    st.markdown(page_bg_img, unsafe_allow_html=True)
    st.warning("در این بخش کارگران درحال کار هستن")
    if st.button('مزاحم کارگران نشوید'):
        st.switch_page('app.py')
#---------------------------------------------------------(import)----------------------------------------------------------
import streamlit as st
import base64
from datetime import datetime
import plotly.graph_objects as go
from streamlit_marquee import streamlit_marquee as nor
from football_api import read_data
import pandas as pd
from database import create_db
#-------------------------------------فانکشن های عکس بک گراند و تنظیمات کانفیگ صفحه----------------------------------------------------------



st.set_page_config(page_title='صفحه اصلی',page_icon='📊',layout='wide')
create_db()
@st.dialog("هشدار")
def welcome_popup():
    st.markdown("""
        <div style="text-align:center; padding:20px;">
            <h1>توجه </h1>
            <h3>این وبسایت در حال حاضر یک نسخه آزمایشی و ساده است و ممکن است دارای باگ های ظاهری و خطاها و نواقص فنی متعددی باشد</h3>
        </div>
    """, unsafe_allow_html=True)

    if st.button("شروع کنید", use_container_width=True):
        st.rerun()


if "welcome_shown" not in st.session_state:
    st.session_state.welcome_shown = True
    welcome_popup()

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")
def bak(bin_file):
    with open(bin_file,'rb')as f:
        data=f.read()
        return base64.b64encode(data).decode()
    
bg=bak('s1.jpg')  
bok=bak('fotb.jpg')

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
st.markdown(page_bg_img, unsafe_allow_html=True)
#---------------------------------------------------تنظیمات نوار بالا صفحه----------------------------------------------------------------

st.markdown("""
<style>

/* فاصله محتوای سایت از بالای صفحه */
.block-container {
    padding-top: 5rem !important;
 }

/* نوار ثابت بالای سایت */
.st-key-navbar {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100% !important;
    z-index: 999999 !important;

    background: linear-gradient(90deg, #1e293b, #0f172a) !important; 
    backdrop-filter: blur(15px);
    -webkit-backdrop-filter: blur(15px);

    padding: 10px 25px;
    border-bottom: 1px solid rgba(255,255,255,0.12);
    
 }


/* ظاهر دکمه ها */
.st-key-navbar button {
    background: transparent !important;
    background-color: #10B981 !important;

    color: white !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 9px !important;
    transition: 0.3s ease;
}

/* افکت موس */
.st-key-navbar button:hover {
    background: rgba(255,255,255,0.2) !important;
    border-color: white !important;
    transform: translateY(-2px);
}

</style>
""", unsafe_allow_html=True)
#---------------------------------------------------------اجزای سایت----------------------------------------------------------


with st.container(key="navbar"):

    col1, col2, col3, col4, col5 = st.columns(
        [2, 1, 1, 1, 1]
    )

    with col1:
        st.markdown("""<h3 calss="hero-icon-text9 ">Goalix </h3>""",unsafe_allow_html=True)

    with col5:
        if st.button("Register/Login", use_container_width=True):
            st.switch_page("pages/authr.py")

fo1,fo2,fo3=st.columns([1,1.1,1])
with fo2:
 with st.container(border=False,key='my-hero-box7'):
    st.markdown("""
    <h1 class="hero-title">Welcom to Goalix </h1>
    """,unsafe_allow_html=True)
#--------------------------------------------------------------------------------------------------------------
so1,so2=st.columns([1,1])
@st.dialog('Coming Soon')
def show():
    st.warning('Under Development:This section is currently under development.')
with so1:
     with st.container(key="my-hero-box"):
      dof1,dof2=st.columns([1,4])
      st.image("https://i.imgur.com/sFFkDI3.png")
      st.markdown("""
          <h1 class="hero-icon-text2">Iranian Persian Gulf League Teams </h1>
          """,unsafe_allow_html=True)
      if st.button('Teams',key="league_btn"):
          show()
no1,no2=st.columns([1,1])
with no2:
     with st.container(key="my-hero-box2"):
         st.image('so3.png')
         st.markdown("""
         <h1 class="hero-icon-text3">Iranian Persian Gulf League Teams </h1>
          """,unsafe_allow_html=True)
         if st.button('Teams',key="league_btn2"):
          show()
lo1,lo2=st.columns([1,1])
with lo1:
     with st.container(key="my-hero-box3"):
          st.image('so2.png')
          st.markdown("""
            <h1 class="hero-icon-text4">Iranian Persian Gulf League Teams </h1>
             """,unsafe_allow_html=True)
          if st.button('Teams',key="league_btn3"):
            show()

         
    


#---------------------------------------------------------------------------------------------------
      
year = datetime.now().year
st.markdown(f"""
<style>
.footer {{
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100%;
    background: rgba(10, 25, 55, 0.92);
    backdrop-filter: blur(12px);
    color: #dceaff;
    text-align: center;
    padding: 12px;
    font-size: 13px;
    border-top: 1px solid rgba(100,160,255,0.2);
    z-index: 999;
}}
</style>

<div class="footer">
 تمامی حقوق این وب‌سایت محفوظ میباشد© {year}
</div>
""", unsafe_allow_html=True)

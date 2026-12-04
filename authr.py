import streamlit as st
from auth import save_user , checker
import set
import mo
import base64
from captcha.image import ImageCaptcha
import random, string
import time
from streamlit_cookies_controller import CookieController
import sqlite3 as sq
import secrets
from database import create_db

#----------------------------------------------------------------------------------------------------------

st.set_page_config(page_title='goalix',page_icon='📊')
if 'Captcha' not in st.session_state:
    st.session_state['Captcha'] = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))

st.markdown("""
    <style>
        /* مخفی کردن هدر بالای صفحه */
        header {visibility: hidden;}
        
        /* مخفی کردن منوی همبرگری (در گوشه بالا سمت راست) - اختیاری */
        #MainMenu {visibility: hidden;}
        
        /* مخفی کردن فوتر (پایین صفحه) - اختیاری */
        footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)
st.markdown("""
    <style>
        /* مخفی کردن متن Press Enter to submit form */
        div[data-testid="InputInstructions"] {
            display: none !important;
        }
    </style>
""", unsafe_allow_html=True)
create_db()
#----------------------------------------------------------------------------------------------------------

def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("assets/style.css")


def bak(bin_file):
    with open(bin_file,'rb')as f:
        data=f.read()
        return base64.b64encode(data).decode()
    
bg=bak('fotb.jpg')  
bok=bak('gg.gif')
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
#----------------------------------------------------------------------------------------------------------

st.markdown("""
<style>

/* Glassmorphism Login Form */
div[data-testid="stForm"] {
    background: rgba(10, 20, 55, 0.38) !important;

    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);

    border: 1px solid rgba(130, 200, 255, 0.35);
    border-radius: 22px;

    padding: 30px;

    box-shadow:
        0 8px 32px rgba(0, 0, 0, 0.35),
        inset 0 0 20px rgba(100, 170, 255, 0.08);
}

/* Input Fields */
div[data-testid="stForm"] input {
    background: rgba(255, 255, 255, 0.10);
    color: white;
    border: 1px solid rgba(150, 200, 255, 0.25);
    border-radius: 10px;
}

/* Login Button */
div[data-testid="stForm"] button {
    background: linear-gradient(
        90deg, #0759bd, #6435c9
    );

    color: white;
    border: none;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

#----------------------------------------------------------------------------------------------------------

controller=CookieController(key='account_cookie')
DB_PATH="accounting.db"
def init_db():
    with sq.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS remember_tokens (
                token TEXT PRIMARY KEY,
                username TEXT,
                expires INTEGER
            )
        """)
init_db()
def create_token(username):
    token = secrets.token_urlsafe(32)
    cok_H=3
    cok_S= cok_H * 60 *60
    expires = int(time.time()) + cok_S

    with sq.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO remember_tokens
            VALUES (?, ?, ?)
        """, (token, str(username), expires))

    return token ,cok_S


def check_token(token):
    with sq.connect(DB_PATH) as conn:

        result = conn.execute("""
            SELECT username
            FROM remember_tokens
            WHERE token = ? AND expires > ?
        """, (token, int(time.time()))).fetchone()

       

    return result[0] if result else None

if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.user:
    token = controller.get("remember_token")

    if token:
        username = check_token(token)

        if username:
            st.session_state.user = username
            st.switch_page("pages/dashbord.py")
            st.stop()




#------------------------------------------------------------------------------------------------
if"user" not in st.session_state:
    st.session_state.user=None
if st.session_state.get('user'):
   st.switch_page('pages/dashbord.py')
   st.stop()



else:
    tab1,tab2=st.tabs(["ورود","ثبت نام"])
#----------------------------------------------------------------------------------------------------------

with tab1:
    st.subheader('ورود به حساب')    
    with st.form('loge'):
        userpas=st.text_input('نام کاربری',placeholder="username")
        password3=st.text_input('رمز عبور:',type='password',placeholder="password")
        bot2=st.form_submit_button('ورود')
        rem=st.checkbox('مرا به خاطر بسپار')
        userpas=userpas.strip()
        password3=password3.strip()
        if bot2:
            rez=checker(userpas,password3)
            if rez:
                st.session_state.user=rez
                if rem:
                   token,cok_S=create_token(rez)
                   controller.set(
                   "remember_token",
                    token,
                    max_age=cok_S,
                    secure=False,
                    same_site="lax")
                else:
                 st.switch_page("pages/dashbord.py")
            else:
             st.error('نام کاربری یا رمز عبور اشتباه هست')
#----------------------------------------------------------------------------------------------------------


with tab2:
    st.markdown("""
    <style>
    /* روش جدید برای راست‌چین کردن متن هشدارها */
    [data-testid="stAlert"] p, [data-testid="stAlert"] div {
        direction: rtl !important;
        text-align: right !important;
        unicode-bidi: plaintext !important;
    }
    </style>
""", unsafe_allow_html=True)
    def checkline():
        username= st.session_state.get("reg_username","")
        if username:
            if set.check_username(username):
                st.session_state.username_error= "این نام کاربری نامعتبره"
            else:
             st.session_state.username_error= ""
        else:
            st.session_state.username_error= ""

    def checkline2():
        email= st.session_state.get("reg_email","")
        if email:
            if mo.check_username2(email):
                st.session_state.email_error= "این جیمیل قبلا ثبت شده است"
            else:
             st.session_state.email_error= ""
        else:
            st.session_state.email_error= ""
    def checkpass():
        password1=st.session_state.get('reg_password1','')
        if password1:
            if len(password1)<8:
                st.session_state.password_error="رمز عبور باید حداقل شامل 8 کاکتر باشد"
            else:
                st.session_state.password_error=""
        else:
            st.session_state.password_error=""

    st.subheader('ساخت حساب جدید')
    with st.container(border=True,key='my-hero-box2'):
        email=st.text_input('جیمیل:',key='reg_email',on_change=checkline2,placeholder='gmail')
        if st.session_state.get('email_error'):
            st.error(st.session_state.email_error)
        username=st.text_input('نام کاربری:',key='reg_username',on_change=checkline,placeholder="username")
        if st.session_state.get('username_error'):
            st.error(st.session_state.username_error)
        password1=st.text_input(' رمز عبور:',key='reg_password1',type='password',on_change=checkpass,placeholder="password")
        if st.session_state.get('password_error'):
            st.error(st.session_state.password_error)
        password2=st.text_input('تکرار رمز عبور:',type='password',placeholder="password")
        bot=st.button('تاید')
        username=username.strip()
        password1=password1.strip()
        password2=password2.strip()
        col1, col2 = st.columns(2)
        image = ImageCaptcha(width=200, height=150)
        data = image.generate(st.session_state['Captcha'])
        col1.image(data)
        user_input = col2.text_input('کد تایید را وارد کنید',key="captcha_input")
        if bot:
            if st.session_state['Captcha'].lower() != user_input.lower().strip():
             st.error("کد تایید اشتباه است، لطفاً دوباره تلاش کنید")
            else:     #------------------------------------------------------------captcha
             if st.session_state.get('email_error') or st.session_state.get('username_error'):
                 st.error("لطفا خطاهارو بر طرف کنید")
             elif not email or not username or not password1 or not password2:
                 st.error(' لطفا  همه  فیلد  هارو  پر   کنید')
             elif not email.endswith('@gmail.com'):
               st.error('لطفا فرمت جیمیل درست وارد کنید')
             elif not username.isascii() or not username.isalnum() or not password1.isascii() or not password1.isalnum() or not password2.isascii() or not password2.isalnum() :
                 st.error('نام کاربری و رمز عبور فقط  بايد شامل حروف انگلیسی باشد')
             elif len(password1)<=8:
                 st.error('تعداد رمز عبور باید حداقل 8 کارکتر باشد') 
             elif password1!=password2:
                 st.error('رمز عبور و تکرار ان یکسان نیست')
             else:
              success=save_user(username,email,password1)
              if success:
                 st.success('حساب با موفقیت ساخته شد')
                 st.session_state.just_registered=True
                 import time
                 time.sleep(2)
                 st.rerun()
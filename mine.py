import streamlit as str
from auth import save_user , checker
import set
import mo
str.set_page_config(page_title='Accounting System',page_icon='📊')


str.title('سیسم حسابداری')

if "user" not in str.session_state:
    str.session_state.user=None

if str.session_state.user:
    str.success('خوش آمدی')
    str.title('پنل کاربری')
    if str.button('خروج از حساب'):
        str.session_state.user =None
        str.rerun()

else:
    tab1,tab2=str.tabs(["ورود","ثبت نام"])

with tab1:
    str.subheader('ورود به حساب')    
    with str.container(border=True):
        userpas=str.text_input('نام کاربری',placeholder="username")
        password3=str.text_input('رمز عبور:',type='password',placeholder="password")
        bot2=str.button('ورود')
        userpas=userpas.strip()
        password3=password3.strip()
        if bot2:
            rez=checker(userpas,password3)
            if rez:
                str.session_state.user=rez
                str.rerun()
            else:
                str.error('نام کاربری یا رمز عبور اشتباه هست')

with tab2:
    str.markdown("""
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
        username= str.session_state.get("reg_username","")
        if username:
            if set.check_username(username):
                str.session_state.username_error= "این نام کاربری نامعتبره"
            else:
             str.session_state.username_error= ""
        else:
            str.session_state.username_error= ""

    def checkline2():
        email= str.session_state.get("reg_email","")
        if email:
            if mo.check_username2(email):
                str.session_state.email_error= "این جیمیل قبلا ثبت شده است"
            else:
             str.session_state.email_error= ""
        else:
            str.session_state.email_error= ""
    def checkpass():
        password1=str.session_state.get('reg_password1','')
        if password1:
            if len(password1)<8:
                str.session_state.password_error="رمز عبور باید حداقل شامل 8 کاکتر باشد"
            else:
                str.session_state.password_error=""
        else:
            str.session_state.password_error=""

    str.subheader('ساخت حساب جدید')
    with str.container(border=True):
        email=str.text_input('جیمیل:',key='reg_email',on_change=checkline2,placeholder='gmail')
        if str.session_state.get('email_error'):
            str.error(str.session_state.email_error)
        username=str.text_input('نام کاربری:',key='reg_username',on_change=checkline,placeholder="username")
        if str.session_state.get('username_error'):
            str.error(str.session_state.username_error)
        password1=str.text_input(' رمز عبور:',key='reg_password1',type='password',on_change=checkpass,placeholder="password")
        if str.session_state.get('password_error'):
            str.error(str.session_state.password_error)
        password2=str.text_input('تکرار رمز عبور:',type='password',placeholder="password")
        bot=str.button('تاید')
        username=username.strip()
        password1=password1.strip()
        password2=password2.strip()
        if bot:
            if str.session_state.get('email_error') or str.session_state.get('username_error'):
                str.error("لطفا خطاهارو بر طرف کنید")
            elif not email or not username or not password1 or not password2:
                str.error(' لطفا  همه  فیلد  هارو  پر   کنید')
            elif not email.endswith('@gmail.com'):
              str.error('لطفا فرمت جیمیل دریست وارد کنید')
            elif not username.isascii() or not username.isalnum() or not password1.isascii() or not password1.isalnum() or not password2.isascii() or not password2.isalnum() :
                str.error('نام کاربری و رمز عبور فقط  بايد شامل حروف انگلیسی باشد')
            elif len(password1)<=8:
                str.error('تعداد رمز عبور باید حداقل 8 کارکتر باشد') 
            elif password1!=password2:
                str.error('رمز عبور و تکرار ان یکسان نیست')
            else:
             success=save_user(username,email,password1)
             if success:
                 str.success('حساب با موفقیت ساخته شد')
                 str.session_state.just_registered=True
                 import time
                 time.sleep(2)
                 str.rerun()
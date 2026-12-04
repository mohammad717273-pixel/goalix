
#---------------------------------------------------------
data = read_data()
standings = data["standings"]
matches = data["matches"]
results = data["results"]
teams = data["teams"]
all_names = [t.get("team_name") for t in teams]
target_team_name =st.selectbox("select team:", all_names)
selected_team = None

# پیدا کردن تیم در لیست تیم‌ها
for t in teams:
    if t.get("team_name") == target_team_name:
        selected_team = t
        break

if selected_team:
    team_name = selected_team.get("team_name")
    team_logo = selected_team.get("team_badge", "")
    players = selected_team.get("players", [])
    
    # --- بخش نمایش کارت تیم با HTML (همون کدی که قبلا ساختیم) ---
    
    html_content = f"""
     <div style="
     background: transparent;  /* پس‌زمینه کاملاً شفاف شد */
     padding: 20px; 
     text-align: center;       /* وسط چین کردن */
     font-family: Tahoma;
     margin-bottom: 20px;
     ">
     <!-- لوگو با پس‌زمینه شفاف و بدون حاشیه سفید -->
     <img src="{team_logo}" style="
        width: 120px; 
        height: 120px; 
        object-fit: contain; 
        background: transparent; /* پس‌زمینه عکس هم شفاف شد */
        border: none;            /* حذف هرگونه حاشیه */
        margin-bottom: 10px;
        filter: drop-shadow(0px 4px 6px rgba(0,0,0,0.5)); /* یک سایه ملایم برای زیبایی */
     ">
    
     <!-- اسم تیم با رنگ سفید -->
     <h1 style="
        margin: 0; 
        font-size: 2.5rem; 
        color: white; 
        text-shadow: 2px 2px 4px rgba(0,0,0,0.7); /* سایه متن برای خوانایی بهتر */
     ">
        {team_name}
     </h1>
       </div>
        """

    st.markdown(html_content, unsafe_allow_html=True)

    
    # --- بخش فیلتر کردن و نمایش نتایج (Results) ---
    st.subheader(":bar_chart: نتایج اخیر این تیم")
    
    # یک لیست خالی برای ذخیره نتایج این تیم
    team_results = []
    
    # اگر دیتای results یک لیست از دیکشنری‌هاست:
    for res in results:
        # باید چک کنیم تیم ما داخل این نتیجه هست یا نه
        # (چون نمیدونم کلیدهای دیتای شما دقیقا چیه، این رو بر اساس کلیدهای رایج نوشتم)
        home_team = res.get("home_team", "") 
        away_team = res.get("away_team", "")
        
        # اگر اسم تیم ما در بازی بود، این بازی رو اضافه کن
        if target_team_name in [home_team, away_team]:
            team_results.append(res)
            
    if team_results:
        df_results = pd.DataFrame(team_results)
        # نمایش جدول نتایج
        st.dataframe(df_results, use_container_width=True)
    else:
        st.info("نتیجه‌ای برای این تیم یافت نشد.")

    # --- بخش نمایش جدول بازیکنان (اختیاری) ---
    st.subheader(":busts_in_silhouette: لیست بازیکنان")
    if players:
        df_players = pd.DataFrame(players)
        cols_to_show = ['player_name', 'player_age', 'player_number', 'player_type']
        existing_cols = [col for col in cols_to_show if col in df_players.columns]
        st.dataframe(df_players[existing_cols], use_container_width=True)
        
else:
    st.error("تیم مورد نظر پیدا نشد.")

#--------------------------------------------------
with so2:
    with st.container(border=False,key='my-hero-box6'):
     vo1,vo2=st.columns([1,1])
     vo3,vo4,vo5,vo6,vo7=st.columns([1,1,1,1,1])
     with vo1:
      #st.image('https://i.imgur.com/mHmTkeR.gif')
      st_donut(
      label="",
      value=30,
      outOf=100,
      size=100,
      value_text_color="#0A0A0A",
      background_stroke_width=10,
      arc_stroke_width=10,
      rounded=True,
      arc_bg_color="#01F83FCC")
      
     with vo3: 
      st.markdown("""
           <h2 class="hero-icon-text5 ">درصد پیشرفت کلی سایت </h2>
           """,unsafe_allow_html=True)
           
     with vo2:
      # st.image('https://i.imgur.com/cHLBRvs.gif')
      st_donut(
      label="",
      value=5,
      outOf=100,
      size=100,
      value_text_color="#0A0A0A",
      background_stroke_width=10,
      arc_stroke_width=10,
      rounded=True,
      arc_bg_color="#F83B01CC")
     with vo4:
        st.markdown("""
        <h2 class="hero-icon-text6 ">درصد پیشرفت ویجت ها </h2>
        """,unsafe_allow_html=True)

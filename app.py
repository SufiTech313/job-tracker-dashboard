import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(page_title="Job Tracker App", layout="wide")

# ---------------- UI STYLE ---------------- #

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.stApp{
background:linear-gradient(135de g,#141E30,#243B55);
color:white;
}

/* Title */

.dashboard-title{
text-align:center;
padding:25px;
}

.dashboard-title h1{
font-size:42px;
font-weight:700;
color:white;
}

.dashboard-title h4{
color:#cbd5e1;
}

/* Metric Cards */

.metric-card{
background:rgba(255,255,255,0.08);
backdrop-filter:blur(10px);
border-radius:15px;
padding:20px;
text-align:center;
box-shadow:0 5px 15px rgba(0,0,0,0.3);
}

/* Buttons */

.stButton>button{
background:linear-gradient(45deg,#6366F1,#8B5CF6);
border:none;
color:white;
padding:10px 18px;
border-radius:8px;
font-weight:600;
transition:0.3s;
}

.stButton>button:hover{
transform:scale(1.05);
background:linear-gradient(45deg,#7C3AED,#9333EA);
}

/* Table */

.stDataFrame{
background:white;
border-radius:10px;
}

/* Sidebar */

[data-testid="stSidebar"]{
background:linear-gradient(#111827,#1F2937);
}

/* Sidebar filter labels */

[data-testid="stSidebar"] label{
color:#FFD700 !important;
font-weight:600;
}

/* Sidebar headings */

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3{
color:#00FFFF !important;
}

/* Follow-up Summary Title */

h3:contains("Follow-up Summary"){
color:#FFA500 !important;
}

/* Follow-up metrics text */

[data-testid="stMetricValue"]{
color:#00BFFF !important;
}

/* Follow-ups section title */

h3:contains("Follow-ups"){
color:#FF69B4 !important;
}

/* Follow-up checkbox text */

.stCheckbox label{
color:#00FFAA !important;
font-weight:600;
}

/* Inputs */

.stTextInput input{
background:#111827;
color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ---------------- #

st.markdown("""
<div class="dashboard-title">
<h1>🚀 Job Tracker Dashboard</h1>
<h4>Track Applications • Follow-ups • Job Status</h4>
</div>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ---------------- #

df = pd.read_csv("jobsv3.csv")

df1 = df.copy()
df1 = df1.dropna(subset=["Companies Name"])
df1 = df1.drop_duplicates(subset=["Companies Name"])

# ---------------- METRICS ---------------- #

st.subheader("📊 Status Overview")

col1,col2,col3 = st.columns(3)

col1.markdown(f"""
<div class="metric-card">
<h3>Total Companies</h3>
<h2>{df1['Companies Name'].nunique()}</h2>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class="metric-card">
<h3>✅ Applied</h3>
<h2>{(df1['Status']=='Applied').sum()}</h2>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class="metric-card">
<h3>⏳ Pending</h3>
<h2>{(df1['Status']=='Pending').sum()}</h2>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- SIDEBAR FILTERS ---------------- #

st.sidebar.title("🔍 Filters")

city = st.sidebar.multiselect(
"Select City",
options=df1["City"].dropna().unique()
)

status = st.sidebar.multiselect(
"Select Status",
options=df1["Status"].dropna().unique()
)

role = st.sidebar.multiselect(
"Select Role",
options=df1["Roles"].dropna().unique()
)

filtered_df = df1.copy()

if city:
    filtered_df = filtered_df[filtered_df["City"].isin(city)]

if status:
    filtered_df = filtered_df[filtered_df["Status"].isin(status)]

if role:
    filtered_df = filtered_df[filtered_df["Roles"].isin(role)]

st.subheader("🏢 Company Data")

if st.button("📊 Show Companies"):
    st.dataframe(filtered_df,use_container_width=True)

# ---------------- FOLLOWUP SUMMARY ---------------- #

st.subheader("📋 Follow-up Summary")

followup_cols=[
"Follow-up-1(24hrs)",
"Follow-up-2(48hrs)",
"Follow-up-3(100 HRS)"
]

total_followups=df1[followup_cols].count().sum()
done_count=(df1[followup_cols]=="DONE").sum().sum()
pending_count=(df1[followup_cols]=="PENDING").sum().sum()

col1,col2,col3=st.columns(3)

col1.metric("Total Follow-ups",total_followups)
col2.metric("✅ Follow-ups Done",done_count)
col3.metric("⏳ Follow-ups Pending",pending_count)

st.markdown("---")

# ---------------- FOLLOWUPS ---------------- #

st.subheader("📌 Follow-ups")

if st.checkbox("Show Companies With Pending Follow-ups"):

    Pending_df=df1[
    (df1["Follow-up-1(24hrs)"]=="PENDING")|
    (df1["Follow-up-2(48hrs)"]=="PENDING")|
    (df1["Follow-up-3(100 HRS)"]=="PENDING")
    ]

    st.dataframe(Pending_df,use_container_width=True)

if st.checkbox("Show Companies With Done Follow-ups"):

    Done_df=df1[
    (df1["Follow-up-1(24hrs)"]=="DONE")|
    (df1["Follow-up-2(48hrs)"]=="DONE")|
    (df1["Follow-up-3(100 HRS)"]=="DONE")
    ]

    st.dataframe(Done_df,use_container_width=True)
import streamlit as st
import pandas as pd
from datetime import date
from database.db import init_db, list_assignments, add_assignment, update_assignment, delete_assignment, list_announcements, add_announcement
from utils.data import TIMETABLE, FAQS, EVENTS
from utils.assistant import answer_question

st.set_page_config(page_title="CampusHub | Smart Campus Assistant", page_icon="🎓", layout="wide")
init_db()
st.markdown("""
<style>
.main{background:#f7f9fc}.block-container{padding-top:1.6rem}
.hero{padding:1.5rem 1.7rem;border-radius:18px;background:linear-gradient(120deg,#14213d,#2563eb);color:white;margin-bottom:1.2rem}
.hero h1{color:white;margin:0}.hero p{color:#e5edff;margin:.4rem 0 0}
div[data-testid="stSidebar"]{background:#111827}div[data-testid="stSidebar"] *{color:#f8fafc}
</style>""", unsafe_allow_html=True)
with st.sidebar:
    st.markdown("## 🎓 CampusHub")
    st.caption("Smart Campus AI Assistant")
    page = st.radio("NAVIGATION", ["Overview","Timetable","Assignments","Announcements","FAQs & Events","Campus Assistant","About Project"])
    st.divider()
    st.caption("Student project • Demo data")
    st.caption("Not an official university portal")

def hero(title, subtitle):
    st.markdown(f'<div class="hero"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

if page == "Overview":
    hero("Your campus, in one place.", "A student workspace for schedules, deadlines, notices and campus questions.")
    assignments, notices = list_assignments(), list_announcements()
    c1,c2,c3 = st.columns(3)
    c1.metric("Assignments",len(assignments))
    c2.metric("Pending tasks",sum(a["status"]!="Completed" for a in assignments))
    c3.metric("Announcements",len(notices))
    st.subheader("📌 Upcoming assignments")
    pending=[a for a in assignments if a["status"]!="Completed"]
    if pending: st.dataframe(pd.DataFrame(pending)[["title","course","due_date","status"]],use_container_width=True,hide_index=True)
    else: st.info("No pending assignments. Add a task in Assignments.")
    st.subheader("📢 Latest announcements")
    for n in notices[:3]:
        with st.container(border=True):
            st.markdown(f"**{n['title']}**"); st.write(n["message"]); st.caption(f"{n['category']} • {n['created_at']}")

elif page == "Timetable":
    hero("Weekly timetable","A sample timetable you can customize.")
    day=st.selectbox("Choose a day",list(TIMETABLE))
    if TIMETABLE[day]: st.dataframe(pd.DataFrame(TIMETABLE[day]),use_container_width=True,hide_index=True)
    else: st.info("No classes listed for this day.")
    st.caption("Illustrative demo entries only. Replace with your verified schedule.")

elif page == "Assignments":
    hero("Assignment tracker","Add tasks, update progress and keep deadlines visible.")
    with st.form("add_assignment",clear_on_submit=True):
        st.subheader("Add an assignment")
        c1,c2=st.columns(2)
        title=c1.text_input("Assignment title",placeholder="e.g. Linked List implementation")
        course=c2.text_input("Course / subject",placeholder="e.g. Data Structures")
        due=st.date_input("Due date",value=date.today())
        if st.form_submit_button("＋ Add assignment",use_container_width=True):
            if title.strip() and course.strip():
                add_assignment(title.strip(),course.strip(),due.isoformat()); st.success("Assignment added."); st.rerun()
            else: st.error("Enter both a title and course.")
    st.subheader("Your assignments")
    for a in list_assignments():
        with st.container(border=True):
            left,mid,right=st.columns([3,2,1])
            left.markdown(f"**{a['title']}**"); left.caption(f"{a['course']} • Due {a['due_date']}")
            status=mid.selectbox("Status",["Pending","In progress","Completed"],index=["Pending","In progress","Completed"].index(a["status"]),key=f"s{a['id']}")
            if status!=a["status"]: update_assignment(a["id"],status); st.rerun()
            if right.button("Delete",key=f"d{a['id']}"): delete_assignment(a["id"]); st.rerun()

elif page == "Announcements":
    hero("Campus announcements","Keep useful notices together. Entries are stored locally.")
    with st.expander("＋ Add an announcement"):
        with st.form("notice",clear_on_submit=True):
            title=st.text_input("Title"); category=st.selectbox("Category",["Academic","Events","General","Placement"]); message=st.text_area("Message")
            if st.form_submit_button("Publish locally"):
                if title.strip() and message.strip(): add_announcement(title.strip(),category,message.strip()); st.success("Added."); st.rerun()
                else: st.error("Enter a title and message.")
    for n in list_announcements():
        with st.container(border=True):
            st.markdown(f"**{n['title']}**"); st.write(n["message"]); st.caption(f"{n['category']} • {n['created_at']}")

elif page == "FAQs & Events":
    hero("FAQs and campus events","A starter knowledge base with example questions and activities.")
    st.subheader("Frequently asked questions")
    for item in FAQS:
        with st.expander(item["question"]): st.write(item["answer"])
    st.subheader("Upcoming events (sample)")
    for e in EVENTS:
        with st.container(border=True):
            st.markdown(f"**{e['name']}**"); st.write(e["description"]); st.caption(f"{e['date']} • {e['category']}")

elif page == "Campus Assistant":
    hero("Campus assistant","Ask a question and retrieve the closest answer from the local FAQ knowledge base.")
    st.info("This starter assistant uses TF-IDF information retrieval. It is not a live university system or a generative LLM.")
    q=st.text_input("What would you like to know?",placeholder="e.g. How can I track my assignments?")
    if st.button("Ask CampusHub",type="primary") and q.strip():
        answer,score=answer_question(q,FAQS)
        st.markdown("### Answer"); st.write(answer); st.caption(f"Local retrieval similarity: {score:.0%}")
    st.write("Try: How do I manage assignment deadlines? • Where can I find timetable information? • How do I get event updates?")

elif page == "About Project":
    hero("About CampusHub","A student-built campus productivity prototype.")
    st.markdown("""
**Problem:** Student information can be scattered across schedules, notices, deadlines and personal reminders.

**Solution:** CampusHub combines a timetable, assignment tracker, announcements, FAQs, events and a searchable campus assistant.

**Technology:** Python, Streamlit, SQLite, Pandas and scikit-learn.

**Current scope:** Standalone local prototype with illustrative sample data. It does not connect to VIT-AP systems, student accounts or official university databases.

**Future improvements:** verified PDF knowledge base with citations, authentication, role-based access, secure deployment and optional LLM integration.
""")
    st.warning("Replace demo data only with information you are authorized to use. Do not present sample notices or schedules as official.")

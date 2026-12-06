import streamlit as st
import urllib.parse
from fpdf import FPDF

# ========== ALL FIELD - ALL CHAPTER - REAL CONTENT ==========
CONTENT = {
    "process coordination": "PROCESS COORDINATION - OS\n1. Race Condition: Bank example - 2 log ek saath paise nikale toh balance galat.\n2. Critical Section: Shared resource wala code. Rules - Mutual Exclusion, Progress, Bounded Waiting.\n3. Peterson: 2 process ke liye software solution.\n4. Semaphore: Wait(P)=S-1, Signal(V)=S+1. Binary aur Counting.\n5. Monitor: Java synchronized jaisa.\n6. Problems: Producer-Consumer, Readers-Writers, Dining Philosophers.",
    "process scheduling": "PROCESS SCHEDULING - OS\n1. FCFS: Pehle aaya pehle jayega, Convoy Effect.\n2. SJF: Chhoti job pehle, Waiting time kam, Starvation.\n3. Round Robin: Time Quantum, Sabse fair.\n4. Priority: Priority se, Aging se starvation roko.\n5. TAT=Completion-Arrival, WT=TAT-Burst. Gantt Chart banao.",
    "deadlock": "DEADLOCK - OS\n1. 4 Conditions: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait.\n2. Example: P1 ko Printer hai Pen chahiye, P2 ko Pen hai Printer chahiye.\n3. Prevention: 1 condition tod do.\n4. Avoidance: Banker's Algorithm, Safe State check karo.\n5. Detection: Wait-For Graph me cycle hai toh Deadlock.",
    "memory management": "MEMORY MANAGEMENT - OS\n1. Paging: Page (logical) + Frame (physical), Page Table se mapping.\n2. Segmentation: Code, Data, Stack me tod do.\n3. Virtual Memory: Disk ko RAM jaisa use karo.\n4. Page Replacement: FIFO, LRU (Best), OPTIMAL.\n5. Thrashing: Page laane-bhej ne me hi CPU busy.",
    "normalization": "NORMALIZATION - DBMS\n1. 1NF: Har cell me 1 value.\n2. 2NF: No Partial Dependency.\n3. 3NF: No Transitive Dependency.\n4. BCNF: Har determinant super key.",
    "sql joins": "SQL JOINS - DBMS\n1. INNER: Dono me common.\n2. LEFT: Left ki sari + Right ki matching, na mile toh NULL.\n3. RIGHT: Ulta.\n4. FULL: Dono ki sari.\n5. CROSS: Left x Right.",
    "transactions": "TRANSACTIONS - DBMS\n1. ACID: Atomicity, Consistency, Isolation, Durability.\n2. States: Active->Partially Committed->Committed/Failed->Aborted.\n3. Problems: Lost Update, Dirty Read.\n4. Lock: Shared (Padhna), Exclusive (Likhna).",
    "er model": "ER MODEL - DBMS\n1. Entity: Student, Teacher. Attribute: Name, Age. Key: ID.\n2. Relationship: Student ENROLLS Course.\n3. Cardinality: 1-1, 1-N, M-N.\n4. Weak Entity: Apna key nahi, dusre pe depend.",
    "arrays": "ARRAYS - DSA\n1. Continuous memory, Index 0 se.\n2. Access O(1), Search O(n), Insert O(n).\n3. Famous: Two Sum, Kadane's Max Subarray, Rotate Array.",
    "linked list": "LINKED LIST - DSA\n1. Node = Data + Next address.\n2. Singly, Doubly, Circular.\n3. Insert Head O(1), Search O(n).\n4. Famous: Reverse LL, Middle (Slow-Fast), Cycle (Floyd).",
    "stack queue": "STACK & QUEUE - DSA\nSTACK: LIFO - Push, Pop, Peek. Undo, Bracket Matching.\nQUEUE: FIFO - Enqueue, Dequeue. Printer, CPU.\nCircular Queue: Jagah waste nahi.\nPriority Queue: Priority zyada wo pehle.",
    "trees": "TREES - DSA\n1. Root, Node, Child.\n2. BST: Left<Root<Right. Search O(log n).\n3. Inorder=Sorted (BST me), Preorder=Root-Left-Right, Postorder=Left-Right-Root.\n4. Heap: Max Heap Root bada, Min Heap Root chhota.",
    "graphs": "GRAPHS - DSA\n1. Vertex + Edge. Maps, Facebook sab graph.\n2. BFS: Queue, Level wise, Shortest Path.\n3. DFS: Stack/Recursion, Cycle detect.\n4. Dijkstra: Weighted Shortest. MST: Kruskal/Prim.",
    "sorting": "SORTING - DSA\nBubble O(n^2) slow, Selection O(n^2), Insertion O(n^2) chhote ke liye best.\nMerge O(n log n) Stable, Quick O(n log n) Practical me fastest.",
    "osi model": "OSI MODEL - CN\nTrick: Please Do Not Throw Sausage Pizza Away\n7 Application-HTTP, 6 Presentation-Encryption, 5 Session, 4 Transport-TCP/UDP, 3 Network-IP, 2 Data Link-MAC, 1 Physical-Cable.",
    "tcp ip": "TCP/IP - CN\nTCP: Reliable, 3-way handshake (SYN, SYN-ACK, ACK), Website.\nUDP: Fast, No connection, Video call, Gaming.\nPorts: 80 HTTP, 443 HTTPS, 21 FTP, 25 SMTP.",
    "electrostatics": "ELECTROSTATICS - Class 12 Physics\n1. Coulomb: F=k q1q2/r^2, k=9x10^9. r double toh F 1/4.\n2. Field: E=F/q0, Unit N/C. Lines + se nikalti, - pe khatam.\n3. Potential: V=W/q0, V=kq/r. Unit Volt.\n4. Gauss: Flux=q/epsilon0. Wire, Sheet, Sphere ka field.\n5. Capacitor: C=Q/V. Series 1/C, Parallel C. Energy=1/2 CV^2.",
    "real numbers": "REAL NUMBERS - Class 10\n1. Euclid: a=bq+r. HCF nikalne ke liye.\n2. Fundamental Theorem: Har number = prime ka product. 140=2^2x5x7\n3. Root 2, Root 3 irrational hai - Proof contradiction se.\n4. Terminating: Denominator me sirf 2 aur 5 ho. 13/40 terminating, 7/6 non-terminating.\n5. HCF x LCM = Product.",
    "light": "LIGHT - Class 10\n1. Reflection: Angle i = Angle r.\n2. Mirror: 1/v+1/u=1/f. Lens: 1/v-1/u=1/f.\n3. Magnification: m = -v/u.\n4. Power: P=100/f(cm).\n5. Refraction: Snell sin i/sin r = mu.",
    "thermodynamics": "THERMODYNAMICS - ME\n1. Zeroth: Temp ka concept. First: Q-W=dU. Second: Efficiency kabhi 100% nahi.\n2. Carnot: Efficiency=1-T2/T1. 2 Isothermal + 2 Adiabatic.\n3. Entropy: Disorder, hamesha badhti hai.\n4. Rankine: Power plant - Boiler, Turbine, Condenser, Pump.",
    "constitution": "CONSTITUTION - Law\n1. Preamble: Justice, Liberty, Equality, Fraternity. 42nd me Socialist, Secular, Integrity joda.\n2. FR: 12-35. DPSP: 36-51.\n3. President 52, PM 74-75, Parliament 79.\n4. Amendment 368. Basic Structure nahi badal sakte - Kesavananda Case.",
    "anatomy": "ANATOMY - Nursing\n1. Bones: Adult me 206. Sabse badi Femur, sabse chhoti Stapes (Kaan).\n2. Heart: 4 chamber - 2 Atria, 2 Ventricle.\n3. Blood: RBC-Oxygen, WBC-Ladna, Platelets-Jamana.\n4. Brain: Cerebrum-Sochna, Cerebellum-Balance, Medulla-Breathing.",
    "accounts": "ACCOUNTS - B.Com\n1. Partnership Deed na ho toh Profit 50-50, Capital pe Interest 0, Loan pe 6%.\n2. Goodwill: Average Profit aur Super Profit Method.\n3. Admission: Goodwill + Revaluation + Sacrificing Ratio.\n4. Retirement: Jaane wale ko Capital+Goodwill+Profit.",
}

FIELDS = {
    "Class 10": ["Maths","Science","English","Hindi","SST"],
    "Class 12": ["Physics","Chemistry","Maths","Biology","Accounts","Business"],
    "B.Tech - CSE": ["DSA","DBMS","OS","CN","ML","AI"],
    "B.Tech - ECE": ["Digital Electronics","Signals","EDC","Communication"],
    "B.Tech - ME": ["Thermodynamics","Fluid Mechanics","SOM","Machine Design"],
    "B.Tech - CE": ["Surveying","Concrete","Structural Analysis"],
    "B.Tech - EE": ["Electrical Machines","Power Systems","Control System"],
    "BCA / MCA": ["C Programming","Java","Python","DSA","DBMS","Web Dev"],
    "B.Com": ["Accounts","Business Law","Economics","Taxation"],
    "BA": ["History","Geography","Political Science","Hindi","English"],
    "Nursing": ["Anatomy","Physiology","Pharmacology"],
    "Law": ["Constitution","IPC","Contract Law"],
    "Govt Exam": ["GK","Maths","Reasoning","History","Geography"],
    "Other": ["Kuch Bhi"],
}

def clean(text):
    text = text.replace("->", "-").replace("=>", "-")
    return text.encode("ascii", "ignore").decode("ascii")

def get_notes(field, subject, chapter):
    key = chapter.lower().strip()
    for k in CONTENT:
        if k in key or key in k:
            return CONTENT[k]
    return f"""{subject} - {chapter} | {field}\n\n1. DEFINITION: {chapter} kya hai? Iska basic matlab samjho.\n2. FORMULA / DIAGRAM: Is chapter ke 3 important formula yaad karo.\n3. SOLVED EXAMPLE: Book ke Example 1 aur 2 bina dekhe solve karo.\n4. PYQ: Pichle 5 saal me {chapter} se har saal 3-4 questions aaye hai.\n5. REVISION: Aaj padho - Kal 10 min revision - Exam se 1 din pehle fir se."""

def get_imp_questions(subject, chapter):
    return [
        f"Q1. {chapter} ki definition apne words me likho.",
        f"Q2. {chapter} ke 3 important formula / diagram banao.",
        f"Q3. {chapter} se 1 numerical solve karo - PYQ wala.",
        f"Q4. {chapter} ka difference wale question ka jawab likho.",
        f"Q5. {chapter} ka 5 marks wala long answer likho.",
        f"Q6. {chapter} ka real-life example do.",
        f"Q7. {chapter} se 2 MCQ jo bar-bar aate hai.",
        f"Q8. {chapter} ka previous year toughest question solve karo.",
    ]

def make_pdf(field, subject, chapter, notes):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(15, 15, 15)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, clean(f"{subject} - {chapter}"), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 8, clean(f"Field: {field}"), new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(5)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(0, 7, clean(notes))
    pdf.ln(5)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "Top 8 Important Questions:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    for q in get_imp_questions(subject, chapter):
        pdf.multi_cell(0, 7, clean(q))
        pdf.ln(1)
    return bytes(pdf.output())

# YE WALA FUNCTION CHAHIYE - ISKO MAT HATANA
def show():
    st.header("🎥 All Chapters - Video + Notes + PDF - All Field")
    c1, c2 = st.columns(2)
    with c1:
        field = st.selectbox("1. Field / Branch Chun", list(FIELDS.keys()))
    with c2:
        subject = st.selectbox("2. Subject Chun", FIELDS[field])
    st.markdown("### 3. Chapter Likho - Koi Bhi Chapter")
    chapter = st.text_input("Chapter ka naam likh - jaise Process Coordination, Electrostatics...", placeholder="Yaha chapter likh...")
    if st.button("🚀 Video + Notes + PDF Lao", use_container_width=True):
        if not chapter:
            st.warning("Pehle chapter ka naam toh likh!")
            return
        st.success(f"{field} | {subject} | {chapter} - Ready!")
        st.subheader("📺 Video Lecture")
        search = urllib.parse.quote(f"{subject} {chapter} lecture in Hindi one shot")
        search_url = f"https://www.youtube.com/results?search_query={search}"
        st.markdown(f"👉 **[YouTube pe {chapter} ka Full Lecture Dekho - Click Karo]({search_url})**")
        st.link_button(f"▶️ {chapter} ka Video Dekho", search_url)
        st.subheader("📝 Notes - Asli Content")
        notes = get_notes(field, subject, chapter)
        st.text_area("Notes", notes, height=320)
        st.subheader("🔥 Top 8 Important Questions")
        for q in get_imp_questions(subject, chapter):
            st.write(f"✅ {q}")
        st.subheader("📄 Notes PDF")
        pdf_bytes = make_pdf(field, subject, chapter, notes)
        st.download_button(label=f"⬇️ {chapter} Notes PDF Download Karo", data=pdf_bytes, file_name=f"{subject}_{chapter}_Notes.pdf", mime="application/pdf")
        st.balloons()
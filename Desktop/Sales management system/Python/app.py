# SALES MANAGEMENT
# ============================================

import streamlit as st
import pandas as pd
import pyodbc
import time


# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Sales Management",
    page_icon="🏢",
    layout="wide"
)

# FULL APP UI STYLE
# ============================================

st.markdown("""
<style>

/* ===========================
   MAIN APP
=========================== */

.stApp{
    background:linear-gradient(
        135deg,
        #dbeafe,
        #eff6ff,
        #f8fafc
    );
}

/* ===========================
   REMOVE TOP GAP
=========================== */

header[data-testid="stHeader"]{
    background:transparent;
    height:0rem;
}

div[data-testid="stToolbar"]{
    top:0rem;
}

div[data-testid="stDecoration"]{
    display:none;
}

div[data-testid="stAppViewContainer"] > .main{
    padding-top:0rem !important;
}

/* ===========================
   FULL PAGE
=========================== */

.block-container{
    width:100%;
    max-width:100% !important;
    padding-top:0.5rem !important;
    padding-bottom:1rem !important;
    padding-left:2rem !important;
    padding-right:2rem !important;
}

section.main > div{
    width:100%;
    max-width:100% !important;
}

/* ===========================
   COLUMN GAP
=========================== */

[data-testid="stHorizontalBlock"]{
    gap:1rem !important;
}

/* ===========================
   SIDEBAR
=========================== */

section[data-testid="stSidebar"]{
    background:#1e293b;
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* Navigation */

section[data-testid="stSidebar"] h1{
    font-size:34px !important;
    font-weight:700 !important;
    margin-bottom:15px !important;
}

section[data-testid="stSidebar"] h2{
    font-size:26px !important;
}

section[data-testid="stSidebar"] label{
    font-size:17px !important;
}

```css
/* ===========================
   KPI CARD
=========================== */

.kpi-card{
    background:#ffffff;
    border:1px solid #e5e7eb;
    border-radius:22px;
    padding:28px;
    height:280px;
    width:100%;
    overflow:hidden;
    box-shadow:0 8px 24px rgba(15,23,42,.08);
    transition:all .3s ease;
    display:flex;
    flex-direction:column;
    justify-content:flex-start;
    align-items:flex-start;
}

.kpi-card:hover{
    transform:translateY(-4px);
    box-shadow:0 14px 32px rgba(0,0,0,.12);
}

.kpi-icon{
    width:70px;
    height:70px;
    border-radius:50%;
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:32px;
    font-weight:bold;
    margin-bottom:18px;
}

.kpi-title{
    font-size:20px;
    font-weight:600;
    color:#475569;
    margin-bottom:18px;
    line-height:1.3;
}

.kpi-value{
    font-size:28px;
    font-weight:700;
    line-height:1.2;
    white-space:nowrap;
    overflow:hidden;
    text-overflow:ellipsis;
}
```
/* ===========================
   INPUTS
=========================== */

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div{
    min-height:48px;
    border-radius:10px;
}

/* ===========================
   BUTTON
=========================== */

div.stButton > button{
    background:#2563eb;
    color:white;
    border:none;
    border-radius:10px;
    height:45px;
    font-weight:600;
}

div.stButton > button:hover{
    background:#1d4ed8;
    color:white;
}

/* ===========================
   TABLE
=========================== */

[data-testid="stDataFrame"]{
    background:white;
    border-radius:14px;
    padding:10px;
    border:1px solid #e2e8f0;
}

/* ===========================
   TITLES
=========================== */

h1{
    color:#0f172a;
    font-size:42px !important;
    font-weight:700 !important;
    margin-top:0rem !important;
    margin-bottom:0.5rem !important;
}

h2{
    color:#0f172a;
    font-size:28px !important;
}

h3{
    color:#0f172a;
    font-size:22px !important;
}

/* ===========================
   LOGIN
=========================== */

.login-container{
    max-width:420px;
    margin:auto;
    margin-top:80px;
    padding:40px;
    background:linear-gradient(
        180deg,
        #ffffff,
        #eff6ff
    );
    border-radius:18px;
    border:1px solid #bfdbfe;
    box-shadow:0 6px 20px rgba(37,99,235,.15);
}

.login-title{
    text-align:center;
    font-size:34px;
    font-weight:700;
    color:#1e3a8a;
    margin-bottom:10px;
}

.login-subtitle{
    text-align:center;
    font-size:16px;
    color:#6b7280;
    margin-bottom:30px;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
# ============================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# USERS
# ============================================

users = {

    "superadmin": {
        "password": "admin123",
        "role": "superadmin",
        "branch": "ALL"
    },

    "Arunkumar": {
        "password": "adminone",
        "role": "admin",
        "branch": 1
    },

    "Ravishankar": {
        "password": "admintwo",
        "role": "admin",
        "branch": 2
    },

    "SureshReddy": {
        "password": "adminthree",
        "role": "admin",
        "branch": 3
    },

    "NehaSharma": {
        "password": "adminfour",
        "role": "admin",
        "branch": 4
    },

    "RahulMehta": {
        "password": "adminfive",
        "role": "admin",
        "branch": 5
    },

    "AmitPatil": {
        "password": "adminsix",
        "role": "admin",
        "branch": 6
    },

    "SubhamGhosh": {
        "password": "adminseven",
        "role": "admin",
        "branch": 7
    },

    "Rajpatel": {
        "password": "admineight",
        "role": "admin",
        "branch": 8
    }
}

# DATABASE CONNECTION
# ============================================

def get_connection():

    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=DESKTOP-R21QJNT\SQLEXPRESS;'
        'DATABASE=Sales_management_System;'
        'Trusted_Connection=yes;'
    )

    return conn


# LOGIN FUNCTION
# ============================================

def login(username, password):

    username = username.lower()

    users_lower = {
        key.lower(): value
        for key, value in users.items()
    }

    if username in users_lower:

        if users_lower[username]["password"] == password:

            original_user = None

            for key in users:

                if key.lower() == username:

                    original_user = key
                    break

            st.session_state.username = original_user

            st.session_state.role = users_lower[username]["role"]

            st.session_state.branch = users_lower[username]["branch"]

            return True

    return False

# PAYMENT SPLIT FUNCTIONS
# ============================================

def add_payment_split(
    sale_id,
    payment_date,
    amount_paid,
    payment_method
):

    conn = get_connection()

    cursor = conn.cursor()

    # INSERT PAYMENT

    insert_query = """
    INSERT INTO payment_splits
    (
        sale_id,
        payment_date,
        amount_paid,
        payment_method
    )
    VALUES (?, ?, ?, ?)
    """

    cursor.execute(
        insert_query,
        (
            sale_id,
            payment_date,
            float(amount_paid),
            payment_method
        )
    )

    conn.commit()

    conn.close()


def get_payment_history(sale_id):

    conn = get_connection()

    query = """
    SELECT
        payment_date,
        amount_paid,
        payment_method
    FROM payment_splits
    WHERE sale_id = ?
    ORDER BY payment_id DESC
    """

    df = pd.read_sql(
        query,
        conn,
        params=[sale_id]
    )

    conn.close()

    return df

# LOGIN PAGE
# ============================================

if not st.session_state.logged_in:

    st.markdown("""
    <div class="login-container">

    <div class="login-title">
    🏢 Sales Management
    </div>

    <div class="login-subtitle">
    Login to Continue
    </div>

    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([2,3,2])

    with center:

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button(
            "Login",
            use_container_width=True
        ):

            if login(username, password):

                st.session_state.logged_in = True

                st.success("Login Successful")

                st.rerun()

            else:

                st.error(
                    "Invalid Username or Password"
                )

    st.stop()

# SIDEBAR
# ============================================

st.sidebar.title("Navigation")

st.sidebar.success(f"Welcome {st.session_state.username}")

menu = st.sidebar.radio(
    "Select Option",
    [
        "📊 Overview",
        "🧾 Sales Entry",
        "👥 Customer Details",
        "💳 Payment Splits",
        "🏬 Branches",
        "🧠 SQL Analytics"
    ]
)

# LOGOUT
# ============================================

if st.sidebar.button("Logout"):

    st.session_state.logged_in = False

    st.rerun()

# DATABASE CONNECTION
# ============================================

conn = get_connection()

# LOAD DATA
# ============================================

query = """
SELECT
    cs.*,
    b.branch_name
FROM customer_sales cs
LEFT JOIN branches b
ON cs.branch_id = b.branch_id
"""

df = pd.read_sql(query, conn)

# DATE CONVERSION
# ============================================

df["sale_date"] = pd.to_datetime(df["sale_date"])

# PENDING AMOUNT
# ============================================

df["pending_amount"] = (
    df["gross_sales"].fillna(0)
    -
    df["received_amount"].fillna(0)
)

# ROLE FILTER
# ============================================

if st.session_state.role == "admin":

    df = df[
        df["branch_id"] == st.session_state.branch
    ]

# DASHBOARD
# ============================================

if menu == "📊 Overview":

    st.title("📊 Sales Dashboard")

    left, col1, col2, col3, col4, right = st.columns([1,2,2,2,2,1])

    with col1:

        branch_options = ["All"] + sorted(
            df["branch_name"].dropna().unique()
        )

        selected_branch = st.selectbox(
            "Branch",
            branch_options
        )

    with col2:

        product_options = ["All"] + sorted(
            df["product_name"].dropna().unique()
        )

        selected_product = st.selectbox(
            "Product",
            product_options
        )

    with col3:

        start_date = st.date_input(
            "Start Date",
            value=df["sale_date"].min()
        )

    with col4:

        end_date = st.date_input(
            "End Date",
            value=df["sale_date"].max()
        )

    filtered_df = df.copy()

    if selected_branch != "All":
        filtered_df = filtered_df[
            filtered_df["branch_name"] == selected_branch
        ]

    if selected_product != "All":
        filtered_df = filtered_df[
            filtered_df["product_name"] == selected_product
        ]

    filtered_df = filtered_df[
        (
            filtered_df["sale_date"] >= pd.to_datetime(start_date)
        )
        &
        (
            filtered_df["sale_date"] <= pd.to_datetime(end_date)
        )
    ]

    total_sales = (
        filtered_df["gross_sales"]
        .fillna(0)
        .sum()
    )

    total_received = (
        filtered_df["received_amount"]
        .fillna(0)
        .sum()
    )

    total_pending = (
        total_sales - total_received
    )

    collection_percent = (
        (total_received / total_sales) * 100
        if total_sales > 0 else 0
    )

    st.divider()

    k1, k2, k3, k4 = st.columns(
    [1.15, 1.15, 1.15, 1.15],
    gap="medium"
)

    # ==========================
    # TOTAL SALES
    # ==========================

    with k1:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon" style="background:#e8f1ff;color:#2563eb;">₹</div>
            <div class="kpi-title">Total Sales</div>
            <div class="kpi-value" style="color:#1d4ed8;">
                ₹ {total_sales:,.0f}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ==========================
    # RECEIVED
    # ==========================

    with k2:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon" style="background:#e8f8ee;color:#15803d;">💳</div>
            <div class="kpi-title">Received Amount</div>
            <div class="kpi-value" style="color:#15803d;">
                ₹ {total_received:,.0f}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ==========================
    # PENDING
    # ==========================

    with k3:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon" style="background:#fff3e6;color:#f97316;">🕒</div>
            <div class="kpi-title">Pending Amount</div>
            <div class="kpi-value" style="color:#f97316;">
                ₹ {total_pending:,.0f}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ==========================
    # COLLECTION %
    # ==========================

    with k4:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon" style="background:#f3ecff;color:#7c3aed;">%</div>
            <div class="kpi-title">Collection %</div>
            <div class="kpi-value" style="color:#7c3aed;">
                {collection_percent:.1f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Customer Sales Table")

    display_df = filtered_df.copy()

    display_df["sale_date"] = display_df[
        "sale_date"
    ].dt.strftime("%Y-%m-%d")

    st.dataframe(
        display_df,
        use_container_width=True
    )

    st.divider()

    
    # PRODUCT WISE SALES CHART
    # ============================================

    st.subheader("Product Wise Sales")

    product_sales = (
        filtered_df.groupby("product_name")["gross_sales"]
        .sum()
        .reset_index()
    )

    st.bar_chart(
        product_sales.set_index("product_name")
    )

    st.divider()

    # BRANCH WISE SALES CHART
    # ============================================

    st.subheader("Branch Wise Sales")

    branch_sales = (
        filtered_df.groupby("branch_name")["gross_sales"]
        .sum()
        .reset_index()
    )

    st.bar_chart(
        branch_sales.set_index("branch_name")
    )

# ADD SALE
# ============================================

elif menu == "🧾 Sales Entry":

    st.title("➕ Add Sale")

    customer_name = st.text_input(
        "Customer Name"
    )

    mobile_number = st.text_input(
        "Mobile Number"
    )

    customer_join_date = st.date_input(
        "Customer Join Date"
    )

    product_name = st.selectbox(
        "Product",
        ["DS", "DA", "BA", "FSD"]
    )

    gross_sales = st.number_input(
        "Gross Sales",
        min_value=0.0
    )

    # REMOVE RECEIVED AMOUNT OPTION
    # DEFAULT VALUE = 0
    received_amount = 0.0

    if st.session_state.role == "superadmin":

        branch_query = """
        SELECT branch_id, branch_name
        FROM branches
        """

        branch_df = pd.read_sql(
            branch_query,
            conn
        )

        branch_dict = dict(
            zip(
                branch_df["branch_name"],
                branch_df["branch_id"]
            )
        )

        selected_branch_name = st.selectbox(
            "Select Branch",
            list(branch_dict.keys())
        )

        branch_id = branch_dict[
            selected_branch_name
        ]

    else:

        branch_id = st.session_state.branch

        st.info(f"Branch ID: {branch_id}")

    # SAVE BUTTON

    if st.button("Save Sale"):

        try:

            # DEFAULT STATUS = OPEN
            status = "Open"

            cursor = conn.cursor()

            insert_query = """
            INSERT INTO customer_sales
            (
                branch_id,
                sale_date,
                name,
                mobile_number,
                product_name,
                gross_sales,
                received_amount,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """

            cursor.execute(
                insert_query,
                (
                    branch_id,
                    customer_join_date,
                    customer_name,
                    mobile_number,
                    product_name,
                    float(gross_sales),
                    float(received_amount),
                    status
                )
            )

            conn.commit()

            st.success(
                "Sale Added Successfully"
            )

            time.sleep(1)

        except Exception as e:

            st.error(f"Error: {e}")

            # CLEAR SESSION STATE

            username = st.session_state.username
            role = st.session_state.role
            branch = st.session_state.branch

            st.session_state.clear()

            # RESTORE LOGIN SESSION

            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = role
            st.session_state.branch = branch

            # REFRESH PAGE

            st.rerun()

        except Exception as e:

            st.error(f"Error: {e}")

# CUSTOMER DETAILS
# ============================================

elif menu == "👥 Customer Details":

    st.title("👥 Customer Details")

    customer_query = """
    SELECT *
    FROM customer_sales
    ORDER BY sale_id DESC
    """

    customer_df = pd.read_sql(
        customer_query,
        conn
    )

    customer_df["sale_date"] = pd.to_datetime(
        customer_df["sale_date"]
    ).dt.strftime("%Y-%m-%d")

    st.dataframe(
        customer_df,
        use_container_width=True
    )

    st.divider()

    st.subheader("Delete Customer")

    delete_sale_id = st.number_input(
        "Enter Sale ID",
        min_value=1,
        step=1
    )

    if st.button("Delete Customer"):

        try:

            delete_query = """
            DELETE FROM customer_sales
            WHERE sale_id = ?
            """

            cursor = conn.cursor()

            cursor.execute(
                delete_query,
                (delete_sale_id,)
            )

            conn.commit()

            st.success(
                "Customer Deleted Successfully"
            )

            time.sleep(1)

            st.rerun()

        except Exception as e:

            st.error(f"Error: {e}")
# PAYMENT SPLITS
# ============================================

elif menu == "💳 Payment Splits":

    st.title("💳 Payment Splits")

    st.subheader("Add Customer Payment")

    payment_sale_id = st.number_input(
        "Sale ID",
        min_value=1,
        step=1,
        key="payment_sale_id"
    )

    payment_date = st.date_input(
        "Payment Date",
        key="payment_date"
    )

    amount_paid = st.number_input(
        "Amount Paid",
        min_value=0.0,
        step=100.0,
        key="amount_paid"
    )

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Cash",
            "UPI",
            "Card"
        ],
        key="payment_method"
    )

    if st.button("Add Payment"):

        try:

            add_payment_split(
                payment_sale_id,
                payment_date,
                amount_paid,
                payment_method
            )

            st.success(
                "Payment Added Successfully"
            )

            time.sleep(1)

            st.rerun()

        except Exception as e:

            st.error(f"Error: {e}")

    st.divider()

    st.subheader("Payment History")

    history_df = get_payment_history(
        payment_sale_id
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

# BRANCH MANAGEMENT
# ============================================
elif menu == "🏬 Branches":

    st.title("🏬 Branch Management")

    branch_query = """
    SELECT *
    FROM branches
    """

    branch_df = pd.read_sql(
        branch_query,
        conn
    )

    st.dataframe(
        branch_df,
        use_container_width=True
    )

# SQL ANALYTICS
# ============================================

elif menu == "🧠 SQL Analytics":

    st.title("🧠 SQL Analytical Queries")

    sql_questions = {

        # ====================================
        # BASIC QUERIES
        # ====================================

        "1. Retrieve all records from customer_sales":
        """
        SELECT * 
        FROM customer_sales
        """,

        "2. Retrieve all records from branches":
        """
        SELECT * 
        FROM branches
        """,

        "3. Retrieve all records from payment_splits":
        """
        SELECT * 
        FROM payment_splits
        """,

        "4. Display all sales with status = 'Open'":
        """
        SELECT *
        FROM customer_sales
        WHERE status = 'Open'
        """,

        "5. Retrieve all sales belonging to Chennai branch":
        """
        SELECT 
            cs.sale_id,
            cs.name,
            cs.product_name,
            cs.gross_sales,
            b.branch_name
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        WHERE b.branch_name = 'Chennai'
        """,

        # ====================================
        # AGGREGATION QUERIES
        # ====================================

        "6. Calculate total gross sales across all branches":
        """
        SELECT 
            SUM(gross_sales) AS total_gross_sales
        FROM customer_sales
        """,

        "7. Calculate total received amount across all sales":
        """
        SELECT 
            SUM(received_amount) AS total_received_amount
        FROM customer_sales
        """,

        "8. Calculate total pending amount across all sales":
        """
        SELECT 
            SUM(gross_sales - received_amount)
            AS total_pending_amount
        FROM customer_sales
        """,

        "9. Count total number of sales per branch":
        """
        SELECT 
            b.branch_name,
            COUNT(cs.sale_id) AS total_sales
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        GROUP BY b.branch_name
        """,

        "10. Find average gross sales amount":
        """
        SELECT 
            AVG(gross_sales) AS average_gross_sales
        FROM customer_sales
        """,

        # ====================================
        # JOIN BASED QUERIES
        # ====================================

        "11. Retrieve sales details along with branch name":
        """
        SELECT 
            cs.sale_id,
            cs.name,
            cs.product_name,
            cs.gross_sales,
            b.branch_name
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        """,

        "12. Retrieve sales details along with total payment received":
        """
        SELECT 
            cs.sale_id,
            cs.name,
            SUM(ps.amount_paid)
            AS total_payment_received
        FROM customer_sales cs
        INNER JOIN payment_splits ps
            ON cs.sale_id = ps.sale_id
        GROUP BY 
            cs.sale_id,
            cs.name
        """,

        "13. Show branch-wise total gross sales":
        """
        SELECT 
            b.branch_name,
            SUM(cs.gross_sales)
            AS total_gross_sales
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        GROUP BY b.branch_name
        """,

        "14. Display sales along with payment method used":
        """
        SELECT 
            cs.sale_id,
            cs.name,
            ps.payment_method,
            ps.amount_paid
        FROM customer_sales cs
        INNER JOIN payment_splits ps
            ON cs.sale_id = ps.sale_id
        """,

        "15. Retrieve sales along with branch admin name":
        """
        SELECT 
            cs.sale_id,
            cs.name,
            b.branch_name,
            b.admin_name
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        """,

        # ====================================
        # FINANCIAL TRACKING QUERIES
        # ====================================

        "16. Find sales where pending amount is greater than 5000":
        """
        SELECT *
        FROM customer_sales
        WHERE (gross_sales - received_amount) > 5000
        """,

        "17. Retrieve top 3 highest gross sales":
        """
        SELECT TOP 3 *
        FROM customer_sales
        ORDER BY gross_sales DESC
        """,

        "18. Find branch with highest total gross sales":
        """
        SELECT TOP 1
            b.branch_name,
            SUM(cs.gross_sales)
            AS total_sales
        FROM customer_sales cs
        INNER JOIN branches b
            ON cs.branch_id = b.branch_id
        GROUP BY b.branch_name
        ORDER BY total_sales DESC
        """,

        "19. Retrieve monthly sales summary":
        """
        SELECT
            FORMAT(sale_date, 'yyyy-MM')
            AS sales_month,

            SUM(gross_sales)
            AS total_sales

        FROM customer_sales

        GROUP BY FORMAT(sale_date, 'yyyy-MM')

        ORDER BY sales_month
        """,

        "20. Calculate payment method-wise total collection":
        """
        SELECT 
            payment_method,
            SUM(amount_paid)
            AS total_collection
        FROM payment_splits
        GROUP BY payment_method
        """
    }

    selected_question = st.selectbox(
        "Select SQL Question",
        list(sql_questions.keys())
    )

    query = sql_questions[selected_question]

    try:

        result_df = pd.read_sql(query, conn)

        st.subheader("📋 Query Output")

        st.dataframe(
            result_df,
            use_container_width=True
        )

        st.download_button(
            label="Download CSV",
            data=result_df.to_csv(index=False),
            file_name="sql_query_output.csv",
            mime="text/csv"
        )

    except Exception as e:

        st.error(f"Query Error: {e}")

# CLOSE CONNECTION
# ============================================
conn.close()





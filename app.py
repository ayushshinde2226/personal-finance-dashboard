import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- CONFIG ----------------

st.set_page_config(
    page_title="Personal Finance Dashboard",
    page_icon="💰",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "show_results" not in st.session_state:
    st.session_state.show_results = False

if "expense_count" not in st.session_state:
    st.session_state.expense_count = 3

# ---------------- INPUT PAGE ----------------

if not st.session_state.show_results:

    st.title("💰 Personal Finance Dashboard")
    st.caption("Track your finances and goals")

    income = st.number_input(
        "💵 Monthly Income (₹)",
        min_value=0,
        value=45000
    )

    st.divider()

    st.subheader("📂 Expense Categories")

    categories = {}

    col1, col2 = st.columns(2)

    with col1:
        if st.button("➕ Add Category"):
            st.session_state.expense_count += 1

    with col2:
        if (
            st.button("➖ Remove Category")
            and st.session_state.expense_count > 1
        ):
            st.session_state.expense_count -= 1

    for i in range(st.session_state.expense_count):

        c1, c2 = st.columns(2)

        with c1:
            category_name = st.text_input(
                f"Category {i+1}",
                key=f"name_{i}"
            )

        with c2:
            amount = st.number_input(
                f"Amount {i+1} (₹)",
                min_value=0,
                key=f"amount_{i}"
            )

        if category_name:
            categories[category_name] = amount

    st.divider()

    st.subheader("🎯 Financial Goal")

    goal_name = st.text_input(
        "Goal Name",
        placeholder="iPhone, Bike, Laptop..."
    )

    goal_cost = st.number_input(
        "Goal Cost (₹)",
        min_value=0
    )

    if st.button(
        "🚀 Analyze Finances",
        use_container_width=True
    ):

        st.session_state.income = income
        st.session_state.categories = categories
        st.session_state.goal_name = goal_name
        st.session_state.goal_cost = goal_cost

        st.session_state.show_results = True
        st.rerun()

# ---------------- RESULTS PAGE ----------------

else:

    income = st.session_state.income
    categories = st.session_state.categories
    goal_name = st.session_state.goal_name
    goal_cost = st.session_state.goal_cost

    expenses = sum(categories.values())
    savings = income - expenses

    savings_rate = (
        (savings / income) * 100
        if income > 0 else 0
    )

    emergency_fund = expenses * 6

    st.title("📊 Financial Dashboard")

    if st.button("⬅ Back To Input Page"):
        st.session_state.show_results = False
        st.rerun()

    # ---------- METRICS ----------

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Income", f"₹{income:,.0f}")
    m2.metric("Expenses", f"₹{expenses:,.0f}")
    m3.metric("Savings", f"₹{savings:,.0f}")
    m4.metric("Savings Rate", f"{savings_rate:.1f}%")

    st.divider()

    # ---------- SAVINGS HEALTH ----------

    st.subheader("📈 Savings Health")

    st.progress(
        min(max(int(savings_rate), 0), 100)
    )

    if savings_rate >= 30:
        st.success("🔥 Outstanding Financial Health")
    elif savings_rate >= 20:
        st.success("✅ Excellent Savings Rate")
    elif savings_rate >= 10:
        st.warning("👍 Good Savings Rate")
    else:
        st.error("⚠️ Savings Need Improvement")

    st.write(
        f"Emergency Fund Target: ₹{emergency_fund:,.0f}"
    )

    st.divider()

    # ---------- EXPENSE DATA ----------

    expense_data = pd.DataFrame(
        list(categories.items()),
        columns=["Category", "Amount"]
    )

    st.subheader("📋 Expense Breakdown")

    st.dataframe(
        expense_data,
        use_container_width=True
    )

    # ---------- DONUT CHART ----------

    st.subheader("🥧 Expense Distribution")

    fig = px.pie(
        expense_data,
        values="Amount",
        names="Category",
        hole=0.55
    )

    fig.update_layout(
        width=500,
        height=350,
        margin=dict(
            l=20,
            r=20,
            t=40,
            b=20
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=False
    )

    # ---------- TOP EXPENSE ----------

    if len(expense_data) > 0:

        highest_expense = expense_data.loc[
            expense_data["Amount"].idxmax()
        ]

        st.info(
            f"💸 Biggest Expense: "
            f"{highest_expense['Category']} "
            f"(₹{highest_expense['Amount']:,.0f})"
        )

    st.divider()

    # ---------- GOAL PLANNER ----------

    if savings > 0 and goal_cost > 0:

        months_needed = goal_cost / savings
        years_needed = months_needed / 12

        st.subheader("🎯 Goal Planner")

        st.write(f"Goal: **{goal_name}**")
        st.write(f"Goal Cost: ₹{goal_cost:,.0f}")

        if months_needed < 12:

            st.success(
                f"🚀 Goal achievable in "
                f"{months_needed:.1f} months"
            )

        else:

            st.warning(
                f"⏳ Goal will take approximately "
                f"{years_needed:.1f} years"
            )

    elif savings <= 0:

        st.error(
            "❌ Expenses are greater than income."
        )

    # ---------- INSIGHTS ----------

    st.divider()

    st.subheader("🧠 Financial Insights")

    if savings_rate >= 30:
        st.success(
            "You are saving aggressively. Consider investing surplus cash."
        )

    elif savings_rate >= 20:
        st.info(
            "Healthy savings rate. Keep building wealth."
        )

    else:
        st.warning(
            "Consider reducing discretionary expenses."
        )

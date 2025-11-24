import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(layout="wide")

st.title("Simple HR Dashboard")

# Generate dummy HR data
@st.cache_data
def generate_hr_data():
    np.random.seed(42)
    num_employees = 100
    departments = ['Sales', 'Marketing', 'Engineering', 'HR', 'Finance']
    data = {
        'Employee ID': range(1, num_employees + 1),
        'Department': np.random.choice(departments, num_employees),
        'Salary': np.random.randint(40000, 120000, num_employees),
        'Age': np.random.randint(22, 60, num_employees),
        'Tenure (Years)': np.random.randint(1, 20, num_employees)
    }
    df = pd.DataFrame(data)
    return df

df = generate_hr_data()

st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Employees", df.shape[0])

with col2:
    st.metric("Average Salary", f"${df['Salary'].mean():,.2f}")

with col3:
    st.metric("Average Tenure", f"{df['Tenure (Years)'].mean():.1f} years")

st.subheader("Employee Distribution by Department")

dept_counts = df['Department'].value_counts().reset_index()
dept_counts.columns = ['Department', 'Number of Employees']
st.bar_chart(dept_counts.set_index('Department'))

st.subheader("Employee Data Table")
st.dataframe(df)
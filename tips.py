
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from PIL import Image

# Page config
st.set_page_config(page_title="Restaurant Tips Insights", layout="wide")

# Title
st.title("🍽️ Restaurant Tips")
st.write("Explore and visualize tipping behavior in restaurants.")

# Optional image
try:
    image = Image.open("tips_image.png")  # replace with your ima
    st.image(image, caption="Restaurant Tips Overview", use_container_width=True)
          # to fit the image on fullsize page column replaced by container
except:
    st.info("Add an image named 'tips_image.png' in your folder to display here.")#is used as a fallback message in case something goes wrong — 
                                                                                  #like if the image file doesn’t exist or can’t be opened.

# Load dataset
@st.cache_data
def load_data():
    df = sns.load_dataset('tips')
    # Ensure categorical columns are recognized
    for col in ['sex', 'smoker', 'day', 'time']:
        df[col] = df[col].astype('category')
    return df

#df = load_data()
#def load_data():
 #   return sns.load_dataset('tips')

df = load_data()
import streamlit as st
import seaborn as sns
import pandas as pd

# Load dataset
df = sns.load_dataset("tips")

# Sidebar filters
st.sidebar.header("🔹 Filters")

#  Checkbox filters day for day in df is a loop it is used to This is a compact way of writing a loop that collects results into a list.
st.sidebar.subheader("Select Days")
selected_days = [day for day in df['day'].unique() if st.sidebar.checkbox(day, True)]#it checks whether the checkbox is ticked (True or not (False

st.sidebar.subheader("Select Meal Timimgs")
selected_times = [t for t in df['time'].unique() if st.sidebar.checkbox(t, True)]

st.sidebar.subheader("Select Smoker")
selected_smokers = [s for s in df['smoker'].unique() if st.sidebar.checkbox(s, True)]

st.sidebar.subheader("Select Gender")
selected_sexes = [g for g in df['sex'].unique() if st.sidebar.checkbox(g, True)]

# --- Filter dataset # for multiple selections, always use .isin().(if we want sat,sun)
filtered_df = df[
    (df['day'].isin(selected_days)) &
    (df['time'].isin(selected_times)) &
    (df['smoker'].isin(selected_smokers)) &
    (df['sex'].isin(selected_sexes))
]

# --- Display ---
st.write("### Filtered Data")
st.dataframe(filtered_df)


# Main navigation
menu = st.sidebar.radio("Navigation", ["Data Overview", "Insights", "Visualization", "Tips Analysis"])

if menu == "Data Overview":
    st.subheader("📁 Dataset Preview")
    st.write("Shape of the dataset:", df.shape)
    st.dataframe(df)


elif menu == 'Insights':
    st.subheader("Insights")
    if not filtered_df.empty:
        # Numeric summary
        st.write("**Number Columns Insights:**")
        st.write(filtered_df.describe())

        # Categorical summary
        cat_df = filtered_df.select_dtypes(include='category')
        if not cat_df.empty:
            st.write("**Categorical columns Insights:**")
            st.write(cat_df.describe())
            #st.write("Categorical columns available:", list(cat_df.columns))
        else:
            st.info("No categorical columns to display.")
    else:
        st.warning("⚠️ No data available for the selected filters.")
elif menu == "Visualization":
    st.subheader("📊 Data Visualization")
    plot_type = st.selectbox("Select Plot Type", ["Scatter Plot", "Bar Chart", "Box Plot", "Histogram",])

    if not filtered_df.empty:
        if plot_type == "Scatter Plot":
            x_col = st.selectbox("X-axis", filtered_df.select_dtypes(include='number').columns)
            y_col = st.selectbox("Y-axis", filtered_df.select_dtypes(include='number').columns)
            hue_col = st.selectbox("Color by (Optional)", [None] + list(filtered_df.columns))
            fig, ax = plt.subplots()
            sns.scatterplot(data=filtered_df, x=x_col, y=y_col, hue=hue_col if hue_col != "None" else None, ax=ax)
            st.pyplot(fig)
 
        elif plot_type == "Bar Chart":
            cat_col = st.selectbox("Select Column for Bar Chart", filtered_df.select_dtypes(include='category').columns)
            fig, ax = plt.subplots()
            filtered_df[cat_col].value_counts().plot(kind='bar', ax=ax)
            st.pyplot(fig)

        elif plot_type == "Box Plot":
            num_col = st.selectbox("Select Column for Box Plot", filtered_df.select_dtypes(include='number').columns)
            fig, ax = plt.subplots()
            sns.boxplot(y=filtered_df[num_col], ax=ax)
            st.pyplot(fig)

        elif plot_type == "Histogram":
            num_col = st.selectbox("Select Column for Histogram", filtered_df.select_dtypes(include='number').columns)
            bins = st.slider("Number of Bins", 5, 100, 30)
            fig, ax = plt.subplots()
            sns.histplot(filtered_df[num_col], bins=bins, kde=True, ax=ax)
            st.pyplot(fig)

    else:
        st.warning("⚠️ No data available for the selected filters.")

elif menu == "Tips Analysis":
    st.subheader("⭐ Tips Insights")

    #  calculation of Tip per Person
    filtered_df['tip_per_person'] = filtered_df['tip'] / filtered_df['size']
    avg_tip_person = round(filtered_df['tip_per_person'].mean(), 2)#round to two decimal place 
    st.metric("💵 Average Tip per Person", f"${avg_tip_person}")#format 

    #  Tips by Day
    st.markdown("### 📅 Average Tip by Day")
    fig, ax = plt.subplots()
    sns.barplot(
        data=filtered_df, 
        x='day', 
        y='tip', 
        ci=None, # remove interval line
        palette='viridis', 
        estimator='mean'#average of tips
    )
    ax.set_ylabel("Average Tip ($)")
    ax.set_xlabel("Day of the Week")
    ax.set_title("Average Tip by Day", fontsize=14, fontweight='bold')
    st.pyplot(fig)#display plots on the web app interface.

    # Tips by Time (Lunch/Dinner)
    st.markdown("### 🍽️ Tip Distribution by Meal Time")
    fig, ax = plt.subplots()
    sns.boxplot(
        data=filtered_df, 
        x='time', 
        y='tip', 
        palette='coolwarm'# blue and red
    )
    ax.set_title("Tip Distribution by Meal Time", fontsize=14, fontweight='bold')
    st.pyplot(fig)

    # - Tips vs Total Bill
    st.markdown("### 🧾 Tip vs Total Bill")
    fig, ax = plt.subplots()
    sns.scatterplot(
        data=filtered_df, 
        x='total_bill', 
        y='tip', 
        hue='day', #based on day of the week
        size='size',#group size
        palette='Set2',#Defines a color scheme 
        alpha=0.8
    )
    ax.set_title("Tip vs Total Bill (Colored by Day, Sized by Group Size)", fontsize=14, fontweight='bold')
    st.pyplot(fig)
    st.sidebar.caption("👨‍🍳 Crafted with love and data 🍽️")
    



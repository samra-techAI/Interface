import streamlit as st
import yagmail
st.title("Talk to Agent")
st.write("This app demonstrates a conversational agent.")

# Take Obtained Marks
obtMarks = st.number_input("Enter Obtained Marks:", min_value = 0,
            max_value = 1100, step = 1)
totalMarks = st.number_input("Enter Total Marks:", min_value=0, max_value=1100, step=1)
# Calculate Percentage
if st.button("Calculate Percentage"):
    if totalMarks > 0:
        per = (obtMarks / totalMarks) * 100             
        st.write(f"Percentage: {per:.2f}")
    else:
        st.write("Total Marks must be greater than 0")



             
             
              
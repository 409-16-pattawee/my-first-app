import streamlit as st

st.title("คำนวณค่า BMI")
st.write("โปรแกรมคำนวณดัชนีมวลกาย")

weight = st.number_input("กรอกน้ำหนักของคุณ (กิโลกรัม):", min_value=1.0, value=1.0)
height = st.number_input("ส่วนสูง (เซนติเมตร):", min_value=1.0, value=1.0)
    
 if st.button("คำนวณ BMI"):
    height_m = height / 100
    bmi = weight / (height_m ** 2)

   st.write("---")
   st.header(f"ค่า BMI ของคุณคือ: **{bmi:.2f}**")

  if bmi < 18.5:
        st.warning("อยู่ในเกณฑ์น้ำหนักน้อยกว่าเกณฑ์ (ผอม)")
    elif 18.5 <= bmi < 23.0:
        st.success("อยู่ในเกณฑ์ปกติ  (สุขภาพดี)")
    elif 23.0 <= bmi < 25.0:
        st.warning("อยู่ในเกณฑ์น้ำหนักเกิน")
    elif bmi < 30:
        st.warning("อยู่ในเกณฑ์ท้วม")
    else:
        st.error("อยู่ในเกณฑ์อ้วน")

st.divider()
st.write("นางสาวปฐวี โกเมนต์ เลขที่16 ม.4/9")

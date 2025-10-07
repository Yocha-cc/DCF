import streamlit as st

st.title("DCF Calculator ")
st.write("Sup! Bro")

def calculate_dcf(fcf_list, discount_rate, growth_rate):
    r = discount_rate / 100
    g = growth_rate / 100
    num_years = len(fcf_list)

    pv_of_fcf = 0
    for t, fcf in enumerate(fcf_list, 1):
        pv = fcf / ((1 + r) ** t)
        pv_of_fcf += pv

    fcf_n = fcf_list[-1]
    
    if r <= g:
        return None, "อัตราคิดลด (r) ต้องมากกว่าอัตราเติบโตระยะยาว (g) ตามหลักการ DCF"
        
    terminal_value = (fcf_n * (1 + g)) / (r - g)
    
    pv_of_tv = terminal_value / ((1 + r) ** num_years)
    
    total_dcf_value = pv_of_fcf + pv_of_tv
    
    return total_dcf_value, None

st.subheader("1. อัตราสำคัญ")
col1, col2 = st.columns(2)

discount_rate = col1.number_input(
    "อัตราคิดลด (Discount Rate, r) %", 
    min_value=0.1, 
    max_value=100.0, 
    value=0.1, 
    step=0.1
)

growth_rate = col2.number_input(
    "อัตราเติบโตคงที่ระยะยาว (g) %", 
    min_value=0.0, 
    max_value=10.0, 
    value=0.0, 
    step=0.1
)

st.subheader("2. คาดการณ์กระแสเงินสด (Free Cash Flow - FCF) รายปี")
fcf_list = []
years = range(1, 6) 

cols = st.columns(5)
for i, year in enumerate(years):
    fcf = cols[i].number_input(
        f"FCF ปีที่ {year}", 
        min_value=0, 
        value=0 * (i + 1), 
        step=100000, 
        key=f"fcf_{year}"
    )
    fcf_list.append(fcf)

if st.button("คำนวณมูลค่า DCF"):
    result, error_message = calculate_dcf(fcf_list, discount_rate, growth_rate)
    
    if error_message:
        st.error(error_message)
    elif result is not None:
        st.subheader("✅ ผลลัพธ์: มูลค่ากิจการตาม DCF")
        st.metric(
            label="มูลค่าปัจจุบันสุทธิ (Net Present Value)", 
            value=f"{result:,.2f} บาท"  
        )
        st.balloons() 
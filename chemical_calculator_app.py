import streamlit as st


st.set_page_config(
    page_title="Kalkulator Heat Duty",
    page_icon=":material/science:",
    layout="centered",
)

st.title("Kalkulator Heat Duty")
st.write(
    "Hitung kebutuhan panas sensible untuk menaikkan temperatur aliran fluida "
    "tanpa perubahan fase."
)
st.latex(r"Q = \dot{m} \, C_p \, (T_{out} - T_{in})")
st.caption(
    "Dengan laju massa dalam kg/s dan Cp dalam kJ/(kg degC), hasil Q adalah kW."
)

with st.form("heat_duty_form"):
    mass_flow = st.number_input(
        "Laju massa (kg/s)",
        min_value=0.01,
        value=2.0,
        step=0.1,
    )
    heat_capacity = st.number_input(
        "Kapasitas panas, Cp (kJ/(kg degC))",
        min_value=0.01,
        value=4.18,
        step=0.1,
    )
    inlet_temperature = st.number_input(
        "Temperatur masuk (degC)",
        min_value=-273.15,
        value=25.0,
        step=1.0,
    )
    outlet_temperature = st.number_input(
        "Temperatur keluar yang diinginkan (degC)",
        min_value=-273.15,
        value=75.0,
        step=1.0,
    )
    submitted = st.form_submit_button("Hitung kebutuhan panas")

if submitted:
    if mass_flow <= 0 or heat_capacity <= 0:
        st.error("Laju massa dan kapasitas panas harus lebih besar dari nol.")
    elif outlet_temperature <= inlet_temperature:
        st.error("Temperatur keluar harus lebih tinggi daripada temperatur masuk.")
    else:
        heat_duty_kw = mass_flow * heat_capacity * (
            outlet_temperature - inlet_temperature
        )
        st.metric("Heat duty", f"{heat_duty_kw:,.2f} kW")
        st.info(
            "Hasil ini mengasumsikan kondisi tunak, Cp konstan, tidak ada perubahan "
            "fase, dan kehilangan panas ke lingkungan diabaikan."
        )

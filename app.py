import streamlit as st
import pandas as pd
import pickle
import sqlite3

from database import (
    create_db,
    register_user,
    login_user,
    save_prediction,
    get_history
)

from io import BytesIO
from reportlab.pdfgen import canvas
create_db()

# Page Configuration
# ==========================
st.set_page_config(
    page_title="AutoPrice AI",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# Login Page First
if not st.session_state.logged_in:

   st.markdown("""
<style>

.login-banner{
    background:linear-gradient(-45deg,#0f172a,#0f766e,#164e63,#1e293b);
    background-size:400% 400%;
    animation:gradientMove 10s ease infinite;
    padding:40px;
    border-radius:25px;
    text-align:center;
    margin-bottom:30px;
    box-shadow:0px 0px 35px rgba(0,229,255,0.25);
}

.login-title{
    color:#00E5FF;
    font-size:55px;
    font-weight:800;
}

.login-sub{
    color:white;
    font-size:22px;
}

@keyframes gradientMove{

0%{
background-position:0% 50%;
}

50%{
background-position:100% 50%;
}

100%{
background-position:0% 50%;
}

}

</style>
""", unsafe_allow_html=True)


if not st.session_state.logged_in:

    st.markdown("""
    <div class="login-banner">

    <h1 class="login-title">
    🚗 AutoPrice AI
    </h1>

    <p class="login-sub">
    AI Powered Car Price Prediction Platform
    </p>

    <p style="color:#d1d5db;font-size:18px;">
    Predict accurate car prices using Machine Learning 🚀
    </p>

    </div>
    """, unsafe_allow_html=True)


    st.title("🔐 AutoPrice AI Login")

    # Glass Effect Login Box
    st.markdown("""
<style>

/* Login Tabs Card */

div[data-testid="stTabs"]{

    background:rgba(15,23,42,0.75);
    backdrop-filter:blur(20px);

    padding:35px;

    border-radius:25px;

    border:1px solid rgba(0,229,255,0.25);

    box-shadow:
    0px 0px 30px rgba(0,229,255,0.15);

}


/* Tab Buttons */

button[data-baseweb="tab"]{

    color:white;
    font-size:18px;
    font-weight:bold;

}


/* Input Box */

div[data-baseweb="input"]{

    background:rgba(255,255,255,0.08);

    border-radius:12px;

}


input{

    color:white !important;

}


/* Login Button */

.stButton>button{

    background:
    linear-gradient(
    90deg,
    #00E5FF,
    #2563EB
    );

    color:white;

    font-size:18px;

    font-weight:bold;

    height:50px;

    border-radius:15px;

    border:none;

    transition:0.3s;

}


.stButton>button:hover{

    transform:translateY(-3px);

    box-shadow:
    0px 0px 25px rgba(0,229,255,0.7);

}


</style>
""", unsafe_allow_html=True)


    left, center, right = st.columns([1,2,1])


    with center:

        tab1, tab2 = st.tabs(["Register", "Login"])


        with tab1:

            reg_user = st.text_input(
                "Username",
                key="reg_user"
            )

            reg_pass = st.text_input(
                "Password",
                type="password",
                key="reg_pass"
            )


            if st.button("Register"):

                success = register_user(
                    reg_user,
                    reg_pass
                )

                if success:
                    st.success("Registration Successful ✅")

                else:
                    st.error("Username Already Exists ❌")



        with tab2:

            login_user_name = st.text_input(
                "Username",
                key="login_user"
            )

            login_password = st.text_input(
                "Password",
                type="password",
                key="login_pass"
            )


            if st.button("Login"):

                if login_user_name.strip() == "" or login_password.strip() == "":

                    st.error(
                        "Username and Password required ❌"
                    )


                else:

                    user = login_user(
                        login_user_name,
                        login_password
                    )


                    if user:

                        st.session_state.logged_in = True
                        st.session_state.username = login_user_name

                        st.rerun()


                    else:

                        st.error(
                            "Invalid Username or Password ❌"
                        )


    st.stop()

# ==========================
# Load Machine Learning Model
# ==========================
model = pickle.load(open("model.pkl", "rb"))

# ==========================
# Custom CSS
# ==========================
st.markdown("""
<style>

/* Background */
.stApp{
    background: linear-gradient(135deg,#0F172A,#1E293B,#334155);
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#111827;
}

/* Hide Streamlit Menu & Footer */
#MainMenu{visibility:hidden;}
footer{visibility:hidden;}


/* Buttons */
.stButton>button{
    width:100%;
    height:55px;
    background:linear-gradient(90deg,#00C6FF,#0072FF);
    color:white;
    font-size:20px;
    font-weight:bold;
    border:none;
    border-radius:12px;
}

.stButton>button:hover{
    transform:scale(1.02);
}

/* Cards */
.metric-card{
    background:#1E293B;
    padding:18px;
    border-radius:15px;
    color:white;
    text-align:center;
    box-shadow:0px 0px 12px rgba(0,229,255,.25);
}

/* Result */
.result-card{
    background:#10B981;
    color:white;
    padding:25px;
    border-radius:18px;
    text-align:center;
    font-size:28px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)


# Sidebar

with st.sidebar:

    st.markdown("# 🚗 AutoPrice AI")

    st.markdown("---")

    st.success("🟢 AI Powered Dashboard")

    st.markdown("### Features")

    st.write("✔ Car Price Prediction")
    st.write("✔ Machine Learning")
    st.write("✔ Instant Result")
    st.write("✔ Smart Dashboard")

    st.markdown("---")

    st.info("""


Prince Kumar

B.Tech CSE
""")

    st.markdown("---")

    st.caption("Version 2.0")

with st.sidebar:

    

    if st.session_state.logged_in:

        st.success(
            f"👋 {st.session_state.username}"
        )

        if st.button("🚪 Logout"):

            st.session_state.logged_in = False
            st.session_state.username = ""

            st.rerun()

# Hero Banner

st.markdown("""
<div style="
background:linear-gradient(90deg,#0F2027,#203A43,#2C5364);
padding:30px;
border-radius:20px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:#00E5FF;font-size:52px;">
 AutoPrice AI
</h1>

<h3 style="color:white;">
AI Powered Car Price Prediction Platform
</h3>

<p style="color:#D1D5DB;">
Predict accurate car prices using Machine Learning.
</p>

</div>
""", unsafe_allow_html=True)

# DATASET LOAD

cars_data = pd.read_csv("Cardetails.csv")

def get_brand_name(car_name):
    return car_name.split(" ")[0]

cars_data["name"] = cars_data["name"].apply(get_brand_name)


# BRAND MAPPING

brand_map = {
    "Maruti":1,"Skoda":2,"Honda":3,"Hyundai":4,"Toyota":5,
    "Ford":6,"Renault":7,"Mahindra":8,"Tata":9,"Chevrolet":10,
    "Datsun":11,"Jeep":12,"Mercedes-Benz":13,"Mitsubishi":14,
    "Audi":15,"Volkswagen":16,"BMW":17,"Nissan":18,"Lexus":19,
    "Jaguar":20,"Land":21,"MG":22,"Volvo":23,"Daewoo":24,
    "Kia":25,"Fiat":26,"Force":27,"Ambassador":28,
    "Ashok":29,"Isuzu":30,"Opel":31
}

fuel_map = {
    "Diesel":1,
    "Petrol":2,
    "CNG":3
}

seller_map = {
    "Individual":1,
    "Dealer":2,
    "Trustmark Dealer":3
}

transmission_map = {
    "Manual":1,
    "Automatic":2
}

owner_map = {
    "First Owner":1,
    "Second Owner":2,
    "Third Owner":3,
    "Fourth & Above Owner":4,
    "Test Drive Car":5
}


# Premium Dashboard Cards

st.markdown("""
<style>

.dashboard-card{

    background:linear-gradient(
        135deg,
        #0f172a,
        #1e293b
    );

    padding:25px;

    border-radius:20px;

    text-align:center;

    color:white;

    border:1px solid rgba(0,229,255,0.25);

    box-shadow:
    0px 0px 20px rgba(0,229,255,0.15);

    transition:0.3s;

}


.dashboard-card:hover{

    transform:translateY(-8px);

    box-shadow:
    0px 0px 35px rgba(0,229,255,0.5);

}


.card-icon{

    font-size:35px;

}


.card-title{

    color:#00E5FF;

    font-size:18px;

    margin-top:10px;

}


.card-value{

    font-size:32px;

    font-weight:800;

}

</style>
""", unsafe_allow_html=True)



c1, c2, c3, c4 = st.columns(4)


with c1:
    st.markdown(f"""
    <div class="dashboard-card">

    <div class="card-icon">🚗</div>

    <div class="card-title">
    Brands
    </div>

    <div class="card-value">
    {len(cars_data["name"].unique())}
    </div>

    </div>
    """, unsafe_allow_html=True)



with c2:
    st.markdown(f"""
    <div class="dashboard-card">

    <div class="card-icon">⛽</div>

    <div class="card-title">
    Fuel Types
    </div>

    <div class="card-value">
    {len(cars_data["fuel"].unique())}
    </div>

    </div>
    """, unsafe_allow_html=True)



with c3:
    st.markdown(f"""
    <div class="dashboard-card">

    <div class="card-icon">📊</div>

    <div class="card-title">
    Records
    </div>

    <div class="card-value">
    {len(cars_data)}
    </div>

    </div>
    """, unsafe_allow_html=True)



with c4:
    st.markdown("""
    <div class="dashboard-card">

    <div class="card-icon">🤖</div>

    <div class="card-title">
    Model
    </div>

    <div class="card-value">
    Linear
    </div>

    </div>
    """, unsafe_allow_html=True)
    
st.markdown("---")


# INPUT FORM

st.markdown("""
<style>

.section-title{

    color:#00E5FF;
    font-size:32px;
    font-weight:800;
    text-align:center;
    margin-bottom:20px;

}


.input-card{

    background:rgba(15,23,42,0.75);

    padding:25px;

    border-radius:20px;

    border:1px solid rgba(0,229,255,0.2);

    box-shadow:
    0px 0px 25px rgba(0,229,255,0.12);

}

</style>
""", unsafe_allow_html=True)


st.markdown(
"""
<div class="section-title">
🚘 Vehicle Information
</div>
""",
unsafe_allow_html=True
)


left, right = st.columns(2)



with left:

    st.markdown(
    '<div class="input-card">',
    unsafe_allow_html=True
    )


    name = st.selectbox(
        "🚗 Car Brand",
        sorted(cars_data["name"].unique())
    )


    fuel = st.selectbox(
        "⛽ Fuel Type",
        list(fuel_map.keys())
    )


    seller_type = st.selectbox(
        "🏷 Seller Type",
        list(seller_map.keys())
    )


    transmission = st.selectbox(
        "⚙ Transmission",
        list(transmission_map.keys())
    )


    owner = st.selectbox(
        "👤 Owner",
        list(owner_map.keys())
    )


    st.markdown(
    "</div>",
    unsafe_allow_html=True
    )




with right:

    st.markdown(
    '<div class="input-card">',
    unsafe_allow_html=True
    )


    year = st.slider(
        "📅 Manufacturing Year",
        1994,
        2024,
        2018
    )


    km_driven = st.number_input(
        "🛣 Kilometers Driven",
        0,
        500000,
        50000
    )


    mileage = st.number_input(
        "⛽ Mileage (km/l)",
        5.0,
        40.0,
        18.0
    )


    engine = st.number_input(
        "🔧 Engine (CC)",
        700,
        5000,
        1200
    )


    max_power = st.number_input(
        "⚡ Max Power (HP)",
        20.0,
        500.0,
        80.0
    )


    seats = st.selectbox(
        "💺 Seats",
        [2,4,5,6,7,8,9,10]
    )


    st.markdown(
    "</div>",
    unsafe_allow_html=True
    )

predict = st.button(" Predict Car Price")

# PREDICTION
# PREDICTION
if predict:

    input_data = pd.DataFrame({
        "name": [brand_map.get(name, 0)],
        "year": [year],
        "km_driven": [km_driven],
        "fuel": [fuel_map.get(fuel, 0)],
        "seller_type": [seller_map.get(seller_type, 0)],
        "transmission": [transmission_map.get(transmission, 0)],
        "owner": [owner_map.get(owner, 0)],
        "mileage": [mileage],
        "engine": [engine],
        "max_power": [max_power],
        "seats": [seats]
    })

    input_data = input_data.astype(float)

    prediction = model.predict(input_data)[0]


    # Price Category
    if prediction < 300000:
        category = "Budget Car"
    elif prediction < 800000:
        category = "Mid Range Car"
    else:
        category = "Premium Car"


    # Save History
    if st.session_state.logged_in:
        save_prediction(
            st.session_state.username,
            name,
            float(prediction)
        )

       # PDF Report
    from io import BytesIO
    from reportlab.pdfgen import canvas

    pdf_buffer = BytesIO()

    p = canvas.Canvas(pdf_buffer)

    # Title
    p.setFont("Helvetica-Bold", 22)
    p.drawString(160, 800, "AutoPrice AI Report")

    # Line
    p.line(50, 785, 550, 785)

    # User Information
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 750, "User Information")

    p.setFont("Helvetica", 12)
    p.drawString(
        70,
        725,
        f"Username: {st.session_state.username}"
    )

    # Vehicle Details
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 680, "Vehicle Details")

    p.setFont("Helvetica", 12)
    p.drawString(70, 655, f"Brand: {name}")
    p.drawString(70, 635, f"Fuel: {fuel}")
    p.drawString(70, 615, f"Transmission: {transmission}")
    p.drawString(70, 595, f"Owner: {owner}")
    p.drawString(70, 575, f"Mileage: {mileage} km/l")
    p.drawString(70, 555, f"Engine: {engine} CC")
    p.drawString(70, 535, f"Power: {max_power} HP")
    p.drawString(70, 515, f"Seats: {seats}")

    # Prediction Result
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 460, "Prediction Result")

    p.setFont("Helvetica-Bold", 16)
    p.drawString(
        70,
        430,
        f"Estimated Price: Rs. {prediction:,.0f}"
    )

    p.setFont("Helvetica", 12)
    p.drawString(70, 405, f"Category: {category}")

    # Footer
    p.line(50, 120, 550, 120)

    p.setFont("Helvetica-Oblique", 10)
    p.drawString(
        140,
        100,
        "Generated by AutoPrice AI - Machine Learning Based Prediction"
    )

    p.save()

    pdf_buffer.seek(0)

    # Download Button
    st.download_button(
        label="📄 Download PDF Report",
        data=pdf_buffer,
        file_name="AutoPrice_AI_Report.pdf",
        mime="application/pdf"
    )

    # Currency Conversion
    exchange_rate = 83
    usd_prediction = prediction / exchange_rate

    # Category
    if prediction < 300000:
        category = "💚 Budget Car"

    elif prediction < 700000:
        category = "💙 Mid Range Car"

    else:
        category = "💎 Premium Car"

    st.markdown("---")

    st.markdown(f"""
    <div style="
    background:linear-gradient(135deg,#0f766e,#115e59);
    padding:35px;
    border-radius:20px;
    text-align:center;
    box-shadow:0px 0px 20px rgba(16,185,129,.4);
    margin-top:25px;
    ">

    <h2 style="color:white;">
    💰 Estimated Car Price
    </h2>

    <h1 style="
    color:#ffffff;
    font-size:52px;
    margin-top:15px;
    ">
    ₹ {prediction:,.0f} <br>
    <span style="font-size:32px;">
    $ {usd_prediction:,.2f}
    </span>
    </h1>

    <h3 style="color:#D1FAE5;">
    {category}
    </h3>

    <p style="
    color:#d1fae5;
    font-size:18px;
    ">
    AI Predicted Market Value
    </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.download_button(
        label="📄 Download PDF Report",
        data=pdf_buffer,
        file_name="AutoPriceAI_Report.pdf",
        mime="application/pdf"
    )
st.markdown("""
<hr>

<center>

<h4 style="color:#00E5FF;">
🚗 AutoPrice AI
</h4>


</center>
""", unsafe_allow_html=True)

# Vehicle Details Card


vehicle_age = 2026 - year

st.markdown(f"""
<div style="
background:#1E293B;
padding:25px;
border-radius:15px;
margin-top:20px;
box-shadow:0px 0px 10px rgba(0,0,0,0.3);
">

<h2 style="color:#00E5FF;text-align:center;">
🚘 Vehicle Details
</h2>

<table style="width:100%; color:white; font-size:18px;">

<tr><td><b>Brand</b></td><td>{name}</td></tr>

<tr><td><b>Fuel</b></td><td>{fuel}</td></tr>

<tr><td><b>Transmission</b></td><td>{transmission}</td></tr>

<tr><td><b>Owner</b></td><td>{owner}</td></tr>

<tr><td><b>Mileage</b></td><td>{mileage} km/l</td></tr>

<tr><td><b>Engine</b></td><td>{engine} CC</td></tr>

<tr><td><b>Power</b></td><td>{max_power} HP</td></tr>

<tr><td><b>Seats</b></td><td>{seats}</td></tr>

<tr><td><b>Vehicle Age</b></td><td>{vehicle_age} Years</td></tr>

</table>

</div>
""", unsafe_allow_html=True)
st.markdown("---")
if st.session_state.logged_in:

    st.markdown("## 📜 Prediction History")

    history = get_history(
        st.session_state.username
    )

    if history:

        history_df = pd.DataFrame(
            history,
            columns=[
                "Car Brand",
                "Predicted Price",
                "Date & Time"
            ]
        )

        st.dataframe(
            history_df,
            use_container_width=True
        )

    else:

        st.info(
            "No prediction history found."
        )

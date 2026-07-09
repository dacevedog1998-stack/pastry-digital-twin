import streamlit as st


from pastry_model import Laminator


from production_rules import (

    PRODUCT_RECIPES,

    calculate_pastry_requirements,

    assign_laminators

)




# =====================================
# Page configuration
# =====================================


st.set_page_config(

    page_title="Pastry Digital Twin",

    layout="wide"

)



st.title(
    "🥐 Pastry Production Digital Twin"
)




# =====================================
# Machines
# =====================================


lam1 = Laminator(

    "Laminator 1",

    [

        "Crust"

    ]

)



lam2 = Laminator(

    "Laminator 2",

    [

        "Puff"

    ]

)




# =====================================
# Product selection
# =====================================


st.subheader(
    "Production Scenario"
)



selected_products = st.multiselect(

    "Select products running",

    list(PRODUCT_RECIPES.keys())

)





# =====================================
# Requirements
# =====================================


requirements = calculate_pastry_requirements(

    selected_products

)



assignment = assign_laminators(

    selected_products

)





# =====================================
# Display products
# =====================================


st.subheader(
    "Active Production"
)



if selected_products:


    for product in selected_products:


        st.write(

            f"✅ {product} - {PRODUCT_RECIPES[product]['line']}"

        )


else:


    st.write(
        "No production selected"
    )





# =====================================
# Display pastry needs
# =====================================


st.subheader(
    "Pastry Requirements"
)



colA, colB = st.columns(2)



with colA:


    st.metric(

        "Puff Required",

        requirements["Puff"]

    )



with colB:


    st.metric(

        "Crust Required",

        requirements["Crust"]

    )





# =====================================
# Laminator status
# =====================================


st.subheader(
    "Laminator Assignment"
)



col1, col2 = st.columns(2)




with col1:


    st.header(
        "Laminator 1"
    )


    st.write(

        "Required:",

        assignment["Laminator 1"]

    )


    st.write(

        "Status:",

        lam1.status

    )




with col2:


    st.header(
        "Laminator 2"
    )


    st.write(

        "Required:",

        assignment["Laminator 2"]

    )


    st.write(

        "Status:",

        lam2.status

    )





# =====================================
# Start button
# =====================================


if st.button(
    "Start Laminators"
):


    if assignment["Laminator 1"] != "OFF":


        lam1.start(

            assignment["Laminator 1"]

        )



    if assignment["Laminator 2"] != "OFF":


        lam2.start(

            assignment["Laminator 2"]

        )


    st.success(

        "Laminators started"

    )
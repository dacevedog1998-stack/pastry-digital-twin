# production_rules.py


# =====================================
# PRODUCT RECIPES
# =====================================

PRODUCT_RECIPES = {


    # -------------------------
    # Polyline products
    # -------------------------


    "JNR_ROLLS": {

        "line": "Polyline",

        "requirements": {

            "Puff": 1

        }

    },


    "STD_ROLLS": {

        "line": "Polyline",

        "requirements": {

            "Puff": 1

        }

    },


    # -------------------------
    # Simple Simon products
    # -------------------------


    "JNR_PIES": {

        "line": "Simple Simon",

        "requirements": {

            "Puff": 2

        }

    },


    "FAMILY_PIES": {

        "line": "Simple Simon",

        "requirements": {

            "Puff": 1,

            "Crust": 1

        }

    },


    "STD_PIES": {

        "line": "Simple Simon",

        "requirements": {

            "Puff": 1,

            "Crust": 1

        }

    }

}




# =====================================
# Calculate pastry requirements
# =====================================

def calculate_pastry_requirements(products):


    total_requirements = {


        "Puff": 0,

        "Crust": 0

    }



    for product in products:


        recipe = PRODUCT_RECIPES.get(product)



        if recipe:


            for pastry, qty in recipe["requirements"].items():


                total_requirements[pastry] += qty



    return total_requirements





# =====================================
# Assign laminators
# =====================================

def assign_laminators(products):


    requirements = calculate_pastry_requirements(products)



    assignment = {


        "Laminator 1": "OFF",

        "Laminator 2": "OFF"

    }



    # Only Laminator 1 can make crust

    if requirements["Crust"] > 0:


        assignment["Laminator 1"] = "Crust"



    # Laminator 2 preferred for puff

    if requirements["Puff"] > 0:


        assignment["Laminator 2"] = "Puff"



    return assignment
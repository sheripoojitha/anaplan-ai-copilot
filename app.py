import streamlit as st
import json

st.set_page_config(
    page_title="Anaplan AI Copilot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Anaplan AI Copilot")
st.caption("Demo Mode - no OpenAI API key required")


def generate_demo_model(prompt_text):
    return {
        "task_1_dimensions_and_lists": {
            "dimensions": [
                {"name": "Product", "type": "List", "code": "PROD"},
                {"name": "Customer", "type": "List", "code": "CUST"},
                {"name": "Region", "type": "List", "code": "REG"},
                {
                    "name": "Sales Representative",
                    "type": "List",
                    "code": "SALESREP"
                },
                {"name": "Month", "type": "Time", "code": "MONTH"}
            ]
        },

        "task_2_modules_and_line_items": {
            "modules": [
                {
                    "name": "SYS Product",
                    "type": "SYS",
                    "purpose": "Product attributes and mappings",
                    "line_items": [
                        "Product Name",
                        "Product Category",
                        "Standard Price"
                    ]
                },
                {
                    "name": "SYS Customer",
                    "type": "SYS",
                    "purpose": "Customer attributes and mappings",
                    "line_items": [
                        "Customer Name",
                        "Customer Region"
                    ]
                },
                {
                    "name": "DAT Sales Input",
                    "type": "DAT",
                    "purpose": "Monthly sales inputs",
                    "line_items": [
                        "Units",
                        "Price"
                    ]
                },
                {
                    "name": "CALC Revenue",
                    "type": "CALC",
                    "purpose": "Revenue calculations",
                    "line_items": [
                        "Units",
                        "Price",
                        "Revenue"
                    ]
                },
                {
                    "name": "OUT Sales Dashboard",
                    "type": "OUT",
                    "purpose": "Sales planning outputs",
                    "line_items": [
                        "Revenue",
                        "Revenue Target",
                        "Variance"
                    ]
                }
            ]
        },

        "task_3_formulas_and_logic": {
            "formulas": [
                {
                    "module": "CALC Revenue",
                    "line_item": "Revenue",
                    "formula": "Units * Price"
                },
                {
                    "module": "OUT Sales Dashboard",
                    "line_item": "Variance",
                    "formula": "Revenue - Revenue Target"
                }
            ]
        },

        "task_4_hierarchies_and_mappings": {
            "hierarchies": [
                {
                    "hierarchy": "Product Hierarchy",
                    "parent": "Product Category",
                    "child": "Product"
                },
                {
                    "hierarchy": "Geographic Hierarchy",
                    "parent": "Region",
                    "child": "Customer"
                }
            ]
        },

        "task_5_documentation_spec": {
            "model_name": "Sales Planning Model",
            "purpose": "Monthly sales planning and revenue target management",
            "naming_standard": "PwC PLANS",
            "module_prefixes": {
                "SYS": "System",
                "DAT": "Data",
                "CALC": "Calculation",
                "OUT": "Output"
            }
        }
    }


prompt = st.text_area(
    "Enter model requirements",
    value="Build a Sales Planning model with Products, Customers, Regions, Sales Representatives, Monthly Sales, Revenue Targets, Units, and Price assumptions.",
    height=180
)


if st.button("Generate Model", type="primary"):

    if not prompt.strip():
        st.error("Please enter model requirements.")
        st.stop()

    result = generate_demo_model(prompt)

    st.success("Demo model generated successfully!")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "1. Dimensions",
        "2. Modules",
        "3. Formulas",
        "4. Hierarchies",
        "5. Documentation"
    ])

    with tab1:
        st.subheader("Dimensions & Lists")
        st.json(result["task_1_dimensions_and_lists"])

    with tab2:
        st.subheader("Modules & Line Items")
        st.json(result["task_2_modules_and_line_items"])

    with tab3:
        st.subheader("Formulas & Logic")
        st.json(result["task_3_formulas_and_logic"])

    with tab4:
        st.subheader("Hierarchies & Mappings")
        st.json(result["task_4_hierarchies_and_mappings"])

    with tab5:
        st.subheader("Documentation Specification")
        st.json(result["task_5_documentation_spec"])

    st.divider()

    st.subheader("Complete Model JSON")

    st.download_button(
        "Download Model JSON",
        data=json.dumps(result, indent=2),
        file_name="anaplan_demo_model.json",
        mime="application/json"
    )


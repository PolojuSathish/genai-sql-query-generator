#importing the libraries
import streamlit as st
from google import genai

#configuration
GOOGLE_API_KEY = "AIzaSyAO4fyPvKDD_leocpO95ZS47EEt38esEF4"   # ⚠️ keep key safe
client = genai.Client(api_key=GOOGLE_API_KEY)

#main function.......layout of page..
def main():
    #page config
    st.set_page_config(page_title="Edureka SQL query generator", page_icon="🤖")

    #layout
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.image("https://via.placeholder.com/200x100?text=Edureka+Logo", width=200)
        st.image("https://via.placeholder.com/200x100?text=SQL+Logo", width=200)

    # Header
    st.markdown("""
    <div style="text-align:center">
        <h1>SQL QUERY GENERATOR</h1>
        <h3>I can generate SQL query for you</h3>
        <h4>With explanation as well</h4>
        <p>This tool allows you to generate SQL queries based on your data</p>
    </div>
    """, unsafe_allow_html=True)

    #input
    text_input = st.text_area("Enter your query in plain English")
    submit_button = st.button("Generate SQL Query")

    # ==============================
    # LOGIC
    # ==============================
    if submit_button and text_input:
        with st.spinner("Generating SQL Query...."):

            # 1 Generate SQL query
            template = """
            Create a SQL query snippet using the below text:
            {text_input}
            Only return SQL query.
            """

            formatted_template = template.format(text_input=text_input)

            response = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=formatted_template
            )

            sql_query = response.text.strip()
            sql_query = sql_query.replace("```sql", "").replace("```", "")

            # 2 Expected output
            expected_output_prompt = f"""
            What would be the expected response of this SQL query:
            {sql_query}
            Provide sample tabular output only.
            """

            eoutput = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=expected_output_prompt
            ).text

            # 3 Explanation
            explanation_prompt = f"""
            Explain this SQL query:
            {sql_query}
            """

            explanation = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=explanation_prompt
            ).text

        # ==============================
        # OUTPUT
        # ==============================
        with st.container():
            st.success("SQL query generated successfully")
            st.code(sql_query, language="sql")

            st.success("Expected output of this query")
            st.markdown(eoutput)

            st.success("Explanation of this query")
            st.markdown(explanation)

# ==============================
# ▶️ ENTRY POINT
# ==============================
if __name__ == "__main__":
    main()
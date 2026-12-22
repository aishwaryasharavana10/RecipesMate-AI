
import streamlit as st
import requests
def get_food_image(food_name):
    try:
        url = "https://www.themealdb.com/api/json/v1/1/search.php"

        response = requests.get(
            url,
            params={"s": food_name},
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        meals = data.get("meals")

        if meals:
            return meals[0].get("strMealThumb")

        st.warning("No matching food image found.")
        return None

    except requests.RequestException as error:
        st.error(f"Image API error: {error}")
        return None

    except Exception as error:
        st.error(f"Image error: {error}")
        return None
# Initialize session state

if "messages" not in st.session_state:
    st.session_state.messages = []

if "generated_recipe" not in st.session_state:
    st.session_state.generated_recipe = ""

if "generated_dish" not in st.session_state:
    st.session_state.generated_dish = ""

from ingestion import process_document
from database import store_chunks, collection
from retrieval import get_relevant_context
from verification import verify_context, format_sources
from llm import generate_answer, generate_recipe



# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="RecipeMate AI",
    page_icon="🍳",
    layout="wide"
)


# ---------------- SESSION STATE ----------------

if "generated_recipe" not in st.session_state:
    st.session_state.generated_recipe = ""

if "generated_dish" not in st.session_state:
    st.session_state.generated_dish = ""


# ---------------- CUSTOM CSS ----------------


st.markdown("""
<style>

/* Main application */
.stApp {
    background: linear-gradient(135deg, #0b1020, #15152b, #101827);
    color: #f5f5f5;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #19152b);
    border-right: 1px solid #34304b;
}

section[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

/* Main heading */
h1 {
    color: #f5a6d8 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #f3c4e5 !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label, .stMarkdown {
    color: #d1d5db;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    background: #171b2d;
    padding: 10px;
    border-radius: 14px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #cbd5e1;
    border-radius: 10px;
    padding: 12px 22px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(90deg, #9333ea, #ec4899);
    color: white !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #20263a !important;
    color: white !important;
    border: 1px solid #45415f !important;
    border-radius: 12px !important;
    padding: 12px !important;
}

/* Input focus */
.stTextInput input:focus,
.stNumberInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #d946ef !important;
    box-shadow: 0 0 8px #9333ea55 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(90deg, #9333ea, #db2777);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 700;
    transition: 0.3s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: linear-gradient(90deg, #a855f7, #ec4899);
    transform: translateY(-2px);
    box-shadow: 0 5px 18px #9333ea55;
}

/* Cards and containers */
div[data-testid="stForm"],
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #191f32;
    border: 1px solid #35314e;
    border-radius: 18px;
    padding: 18px;
}

/* File uploader */
div[data-testid="stFileUploader"] {
    background: #1b2236;
    border: 1px dashed #a855f7;
    border-radius: 14px;
    padding: 12px;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #1b2236;
    border: 1px solid #38334f;
    border-radius: 16px;
    padding: 14px;
    margin-bottom: 12px;
}

/* Horizontal divider */
hr {
    border-color: #39344f;
}

/* Captions */
.stCaption {
    color: #9ca3af !important;
}

/* Success and warning messages */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-thumb {
    background: #7541a8;
    border-radius: 10px;
}
/* Remove white space and style Streamlit header */
header[data-testid="stHeader"] {
    background: #0b1020 !important;
    height: 0px !important;
}

/* Remove extra top spacing */
.block-container {
    padding-top: 0.5rem !important;
    padding-bottom: 2rem !important;
}

/* Match the entire app background */
[data-testid="stAppViewContainer"] {
    background: #0b1020 !important;
}

/* Hide extra toolbar decoration */
[data-testid="stToolbar"] {
    background: transparent !important;
}
    .stTextInput input,
.stTextArea textarea {
    color: black !important;
    background-color: white !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #666666 !important;
    opacity: 1;
}
/* Chat input box */
.stChatInput textarea {
    color: black !important;
    background-color: white !important;
    -webkit-text-fill-color: black !important;
}

.stChatInput textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
}
</style>
""", unsafe_allow_html=True)



# ---------------- SIDEBAR ----------------

st.markdown("""
<div style="padding: 15px 5px 25px 5px;">
    <h1 style="font-size: 42px; margin-bottom: 5px;">
        🍳 RecipeMate AI
    </h1>
    <p style="font-size: 16px; color: #aab2c8;">
        Your intelligent cooking companion.
        Discover recipes, explore ingredients and cook smarter.
    </p>
</div>
""", unsafe_allow_html=True)


with st.sidebar:

    st.caption("Your personal AI cooking companion")

    st.divider()

    st.markdown("### 📚 My Recipe Library")

    uploaded_files = st.file_uploader(
        "Upload your recipe documents",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", use_container_width=True):

        if not uploaded_files:
            st.warning("Please upload a PDF or TXT file first.")

        else:

            total_chunks = 0

            for uploaded_file in uploaded_files:

                try:

                    chunks = process_document(uploaded_file)

                    if not chunks:
                        st.warning(
                            f"No readable text in {uploaded_file.name}"
                        )
                        continue

                    store_chunks(chunks, uploaded_file.name)

                    total_chunks += len(chunks)

                    st.success(
                        f"Added: {uploaded_file.name}"
                    )

                except Exception as error:
                    st.error(
                        f"Could not process {uploaded_file.name}: {error}"
                    )

            if total_chunks > 0:
                st.success("Your recipe documents are ready!")

    st.divider()

    st.caption("Upload PDF or TXT files to ask questions from your recipes.")

    if st.button("Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()
    
       


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-heading">🍳 RecipeMate AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-heading">'
    'Discover recipes, explore ingredients and learn cooking step by step.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- APPLICATION TABS ----------------

recipe_tab, assistant_tab = st.tabs([
    "🍽️ Create a Recipe",
    "💬 Ask My Recipes"
])

# ==================================================
# TAB 1: CREATE A NEW RECIPE
# ==================================================

with recipe_tab:

    st.markdown(
        "## 🔍 What would you like to cook?"
    )

    st.write(
        "Enter a dish name and get ingredients, "
        "quantities and step-by-step cooking instructions."
    )

    # Recipe generation form
    with st.form("recipe_form"):

        dish_name = st.text_input(
            "Dish Name",
            placeholder="Example: Chicken Biryani, Paneer Butter Masala"
        )

        servings = st.number_input(
            "Number of Servings",
            min_value=1,
            max_value=20,
            value=2,
            step=1
        )

        generate_button = st.form_submit_button(
            "✨ Generate Recipe",
            use_container_width=True
        )

    # Generate recipe after form submission
    if generate_button:

        if not dish_name.strip():

            st.warning("Please enter a dish name.")

        else:

            with st.spinner("👨‍🍳 Preparing your recipe..."):

                try:

                    recipe = generate_recipe(
                        dish_name.strip(),
                        int(servings)
                    )

                    st.session_state.generated_recipe = recipe
                    st.session_state.generated_dish = dish_name.strip()

                except Exception as error:

                    st.error(
                        f"Recipe generation failed: {error}"
                    )

  # Display generated recipe
if st.session_state.get("generated_recipe"):

    st.divider()

    st.markdown("## 👨‍🍳 Your Recipe")

    dish_name = st.session_state.generated_dish
    image_url = get_food_image(dish_name)

    if image_url:
        st.image(
            image_url,
            caption=dish_name,
            width=350
        )
    else:
        st.info("Food image is not available for this dish.")

    st.markdown(
        st.session_state.generated_recipe
    )

    st.caption(
        "AI-generated recipe. Cooking times and quantities "
        "may need adjustment based on your ingredients "
        "and cooking equipment."
    )
 

# ==================================================
# TAB 2: ASK QUESTIONS FROM UPLOADED RECIPES
# ==================================================

with assistant_tab:

    st.markdown(
        '<div class="section-heading">💬 Ask Your Recipe Assistant</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Ask questions about the recipes you uploaded. "
        "Answers are based on your documents."
    )

    if collection.count() == 0:

        st.info(
            "Your recipe library is empty. Upload a PDF or TXT "
            "document from the sidebar and click Process Documents."
        )

    # Display chat history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                with st.expander("📖 View Recipe Sources"):

                    for source in message["sources"]:
                        st.write(source)

    # Chat input

    question = st.chat_input(
        "Ask about ingredients, quantities or cooking steps..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching your recipe documents..."):

                try:

                    if collection.count() == 0:

                        answer = (
                            "Please upload and process a recipe document "
                            "before asking questions here."
                        )

                        sources = []

                    else:

                        context = get_relevant_context(question)

                        if verify_context(context):

                            answer = generate_answer(
                                question,
                                context
                            )

                            sources = format_sources(context)

                        else:

                            answer = (
                                "Sorry, I could not find this information "
                                "in your uploaded recipe documents."
                            )

                            sources = []

                    st.markdown(answer)

                    if sources:

                        with st.expander("📖 View Recipe Sources"):

                            for source in sources:
                                st.write(source)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as error:

                    error_message = f"Something went wrong: {error}"

                    st.error(error_message)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_message,
                        "sources": []
                    })


{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "0697d26d-40a2-4291-ad8c-138079bc3749",
   "metadata": {},
   "outputs": [],
   "source": [
    "#libraries\n",
    "import streamlit as st\n",
    "import datetime"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "3174ba02-b803-449d-9fac-86ad80a3e70d",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2025-08-29 15:25:05.489 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.490 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.491 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.492 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.493 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.493 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.494 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.494 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.495 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.495 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.496 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.497 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.497 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.498 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.498 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.499 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.499 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.500 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.501 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.501 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.502 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.503 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.503 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.504 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.505 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2025-08-29 15:25:05.505 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "# Page config\n",
    "st.set_page_config(\n",
    "    page_title=\"🎓 Students Data Insights Assistant\",\n",
    "    page_icon=\"📊\",\n",
    "    layout=\"wide\"\n",
    ")\n",
    "\n",
    "# Title\n",
    "st.title(\"🎓  Students Data Insights Assistant\")\n",
    "st.markdown(\"Hey I am your Students Data Analyst AI /n Ask questions about student data and get instant insights.\")\n",
    "\n",
    "# Sidebar\n",
    "with st.sidebar:\n",
    "    st.header(\"⚙️ Options\")\n",
    "    st.write(\"Here you’ll be able to set filters later (year, branch, etc.).\")\n",
    "    st.divider()\n",
    "    #st.markdown(\"Made with ❤️ using Streamlit + n8n + BigQuery\")\n",
    "\n",
    "# Main area\n",
    "st.subheader(\"💬 Ask your Question Senorita\")\n",
    "\n",
    "# Input\n",
    "query = st.text_input(\"Type your question (e.g., 'Show me total fees collected in 2024')\")\n",
    "\n",
    "# History placeholder\n",
    "if \"history\" not in st.session_state:\n",
    "    st.session_state.history = []\n",
    "\n",
    "# Button\n",
    "if st.button(\"🔍 Analyze\"):\n",
    "    if query:\n",
    "        # Placeholder (later connect to webhook)\n",
    "        answer = \"✅ This is a placeholder result. Backend will process the query.\"\n",
    "        \n",
    "        # Save history\n",
    "        st.session_state.history.append({\n",
    "            \"time\": datetime.datetime.now().strftime(\"%H:%M:%S\"),\n",
    "            \"query\": query,\n",
    "            \"answer\": answer\n",
    "        })\n",
    "        \n",
    "        # Show result\n",
    "        st.success(\"Query processed successfully!\")\n",
    "        st.markdown(f\"**Your Question:** {query}\")\n",
    "        st.markdown(f\"**AI Answer:** {answer}\")\n",
    "    else:\n",
    "        st.warning(\"Please enter a question!\")\n",
    "\n",
    "# Show history of queries\n",
    "if st.session_state.history:\n",
    "    st.subheader(\"📜 Query History\")\n",
    "    for item in reversed(st.session_state.history[-5:]):  # show last 5\n",
    "        st.markdown(f\"🕒 {item['time']} — **Q:** {item['query']}  \\n👉 **A:** {item['answer']}\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None ,
   "id": "37e429e3-021a-46b5-8037-6a7495608804",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

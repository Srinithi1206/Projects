import streamlit as st

# --- Theme Configuration using Custom CSS ---
st.set_page_config(page_title="Pink Todo App", page_icon="💖", layout="centered")

def local_css():
    st.markdown("""
    <style>
    /* Main app background */
    .stApp {
        background: linear-gradient(135deg, #ffe6f2 0%, #ffcce6 100%);
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #d81b60 !important;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Custom container for task items */
    .task-container {
        background-color: rgba(255, 255, 255, 0.85);
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 20px; /* Spacing between tasks */
        box-shadow: 0 4px 6px rgba(216, 27, 96, 0.1);
        border-left: 5px solid #ff4081;
        transition: transform 0.2s ease;
    }
    .task-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(216, 27, 96, 0.15);
    }
    
    .completed-task {
        opacity: 0.6;
        border-left: 5px solid #4caf50;
    }
    
    /* Title text inside task */
    .task-title {
        margin: 0; 
        color: #880e4f;
        font-size: 1.2em;
        font-weight: bold;
    }

    .completed-task .task-title {
        text-decoration: line-through;
    }
    
    /* Status tags */
    .status-badge {
        display: inline-block;
        padding: 4px 8px;
        border-radius: 12px;
        font-size: 0.8em;
        font-weight: bold;
    }
    .status-pending { background-color: #ffe0b2; color: #e65100; }
    .status-completed { background-color: #c8e6c9; color: #2e7d32; }
    
    </style>
    """, unsafe_allow_html=True)

local_css()

# --- Initialize session state ---
if 'todos' not in st.session_state:
    st.session_state.todos = []

# --- App Header ---
st.markdown("<h1 style='text-align: center;'>💖 My Pink Todo List 💖</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #c2185b;'>Organize your tasks with style!</p>", unsafe_allow_html=True)
st.divider()

# --- Sidebar for Filtering/Actions ---
with st.sidebar:
    st.markdown("### 🛠️ Controls")
    filter_option = st.radio("Filter Tasks", ["All", "Pending", "Completed"])
    
    if st.button("🗑️ Clear All Tasks"):
        st.session_state.todos = []
        st.rerun()

# --- Main App Logic ---

# Form to add a new task
with st.container():
    st.markdown("### ➕ Add New Task")
    with st.form(key='add_todo_form', clear_on_submit=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            new_task = st.text_input("Task Description")
        with col2:
            due_date = st.date_input("Due Date")
        
        submit_button = st.form_submit_button("Add Task")
        
        if submit_button and new_task.strip():
            # Add new task to state
            st.session_state.todos.append({
                "id": len(st.session_state.todos),
                "task": new_task.strip(),
                "completed": False,
                "due_date": due_date
            })
            st.success("Task added!")
            st.rerun()

st.divider()
st.markdown("### 📋 Your Tasks")

# Filter tasks based on selection
display_todos = st.session_state.todos
if filter_option == "Pending":
    display_todos = [t for t in display_todos if not t['completed']]
elif filter_option == "Completed":
    display_todos = [t for t in display_todos if t['completed']]

if not display_todos:
    st.info("No tasks to show! Treat yourself to a break. ☕")
else:
    for i, t in enumerate(display_todos):
        container_class = "task-container completed-task" if t['completed'] else "task-container"
        badge = "<span class='status-badge status-completed'>Completed</span>" if t['completed'] else "<span class='status-badge status-pending'>Pending</span>"
        
        st.markdown(f"""
        <div class='{container_class}'>
            <div class='task-title'>{t['task']}</div>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 8px;">
                <small style="color: #666; font-weight: 500;">📅 Due: {t['due_date']}</small>
                {badge}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        c1, c2, c3 = st.columns([1, 1, 4])
        with c1:
            if not t['completed']:
                if st.button("✅ Done", key=f"complete_{t['id']}_{i}"):
                    st.session_state.todos[t['id']]['completed'] = True
                    st.rerun()
            else:
                if st.button("⏪ Undo", key=f"undo_{t['id']}_{i}"):
                    st.session_state.todos[t['id']]['completed'] = False
                    st.rerun()
        with c2:
            if st.button("🗑️ Delete", key=f"del_{t['id']}_{i}"):
                # Remove from state
                st.session_state.todos = [task for task in st.session_state.todos if task['id'] != t['id']]
                # Re-index
                for idx, task in enumerate(st.session_state.todos):
                    task['id'] = idx
                st.rerun()
        st.markdown("<br>", unsafe_allow_html=True)

st.divider()
st.markdown("<p style='text-align: center; color: #888; font-size: 0.9em; font-weight: bold;'>Built with ✨ Streamlit & Custom Pink UI</p>", unsafe_allow_html=True)

"""
CycleFix AI - Engineering Cycle Time Optimization Dashboard
A modern, interactive dashboard for engineering managers in mid-market SaaS.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="CycleFix AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for dark mode and professional styling
st.markdown("""
<style>
    /* Dark mode theme */
    .stApp {
        background-color: #0E1117;
    }

    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #1E2127 0%, #2D3139 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }

    .logo {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667EEA 0%, #764BA2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }

    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #1E2127 0%, #2D3139 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667EEA;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 6px 12px rgba(102, 126, 234, 0.3);
    }

    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0.5rem 0;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #8B92A7;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .metric-trend {
        font-size: 0.9rem;
        margin-top: 0.5rem;
    }

    .trend-up {
        color: #F56565;
    }

    .trend-down {
        color: #48BB78;
    }

    .trend-neutral {
        color: #ECC94B;
    }

    /* Insights panel */
    .insights-panel {
        background: #1E2127;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #48BB78;
    }

    /* Chat interface */
    .chat-container {
        background: #1E2127;
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid #2D3139;
    }

    .chat-message {
        background: #2D3139;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #667EEA 0%, #764BA2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.2s;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'selected_team' not in st.session_state:
    st.session_state.selected_team = 'All Teams'
if 'date_range' not in st.session_state:
    st.session_state.date_range = 'Last 30 Days'
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []
if 'simulated_data' not in st.session_state:
    st.session_state.simulated_data = None

# Sample data generation
def generate_sample_data():
    """Generate realistic sample data for demonstration"""
    np.random.seed(42)

    # Developer data
    developers = [
        {'name': 'Junior A', 'level': 'Junior', 'prs_per_week': 18, 'load': 0.9},
        {'name': 'Junior B', 'level': 'Junior', 'prs_per_week': 16, 'load': 0.85},
        {'name': 'Mid C', 'level': 'Mid', 'prs_per_week': 12, 'load': 0.65},
        {'name': 'Mid D', 'level': 'Mid', 'prs_per_week': 14, 'load': 0.75},
        {'name': 'Senior E', 'level': 'Senior', 'prs_per_week': 8, 'load': 0.45},
        {'name': 'Senior F', 'level': 'Senior', 'prs_per_week': 10, 'load': 0.55},
        {'name': 'Junior G', 'level': 'Junior', 'prs_per_week': 17, 'load': 0.88},
        {'name': 'Mid H', 'level': 'Mid', 'prs_per_week': 13, 'load': 0.70},
        {'name': 'Senior I', 'level': 'Senior', 'prs_per_week': 9, 'load': 0.50},
        {'name': 'Mid J', 'level': 'Mid', 'prs_per_week': 11, 'load': 0.60},
        {'name': 'Junior K', 'level': 'Junior', 'prs_per_week': 15, 'load': 0.80},
        {'name': 'Senior L', 'level': 'Senior', 'prs_per_week': 7, 'load': 0.40},
    ]

    return pd.DataFrame(developers)

# Header
def render_header():
    """Render the dashboard header"""
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])

    with col1:
        st.markdown('<div class="logo">🚀 CycleFix AI</div>', unsafe_allow_html=True)

    with col2:
        if st.button("🔗 Connect GitHub"):
            st.info("GitHub OAuth integration coming soon")

    with col3:
        if st.button("🔗 Connect Jira"):
            st.info("Jira OAuth integration coming soon")

    with col4:
        if st.button("📧 Connect Gmail"):
            st.info("Gmail OAuth integration coming soon")

    st.markdown("---")

    col1, col2, col3 = st.columns([2, 2, 2])

    with col1:
        st.session_state.date_range = st.selectbox(
            "Date Range",
            ["Last 7 Days", "Last 30 Days", "Last 90 Days", "Custom"],
            index=1
        )

    with col2:
        st.session_state.selected_team = st.selectbox(
            "Team",
            ["All Teams", "Team Alpha", "Team Beta", "Team Gamma"]
        )

    with col3:
        st.write("")  # Spacer

# Key metrics cards
def render_metrics():
    """Render the key metrics cards"""
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Avg Cycle Time</div>
            <div class="metric-value">8.2 days</div>
            <div class="metric-trend trend-up">↑ 2% vs last period</div>
            <div style="font-size: 0.8rem; color: #8B92A7; margin-top: 0.5rem;">
                Elite benchmark: 1 day
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Deployment Frequency</div>
            <div class="metric-value">Weekly</div>
            <div class="metric-trend trend-neutral">⚠ Medium</div>
            <div style="font-size: 0.8rem; color: #8B92A7; margin-top: 0.5rem;">
                Target: Daily deploys
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Review Bottleneck</div>
            <div class="metric-value">55%</div>
            <div class="metric-trend trend-up">🔥 High impact</div>
            <div style="font-size: 0.8rem; color: #8B92A7; margin-top: 0.5rem;">
                Main bottleneck stage
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Burnout Risk</div>
            <div class="metric-value">32%</div>
            <div class="metric-trend trend-up">⚠️ Warning</div>
            <div style="font-size: 0.8rem; color: #8B92A7; margin-top: 0.5rem;">
                4 devs at risk
            </div>
        </div>
        """, unsafe_allow_html=True)

# Sankey/Funnel chart
def render_cycle_funnel():
    """Render the cycle time funnel/Sankey chart"""
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="black", width=0.5),
            label=["PRs Created", "Code Review", "Approved", "Deployed"],
            color=["#667EEA", "#F56565", "#ECC94B", "#48BB78"]
        ),
        link=dict(
            source=[0, 0, 1, 2],
            target=[1, 2, 2, 3],
            value=[55, 20, 20, 25],
            color=["rgba(246, 85, 101, 0.4)", "rgba(236, 201, 75, 0.4)",
                   "rgba(236, 201, 75, 0.4)", "rgba(72, 187, 120, 0.4)"],
            customdata=["55% of PRs stuck in review (Mon-Thu bottleneck)",
                       "20% fast-tracked",
                       "75% approval rate",
                       "25% deployment rate"],
            hovertemplate='%{customdata}<extra></extra>',
        )
    )])

    fig.update_layout(
        title={
            'text': "Cycle Time Flow - Stage Distribution",
            'font': {'size': 18, 'color': '#FFFFFF'}
        },
        font=dict(size=12, color='#FFFFFF'),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(30, 33, 39, 1)',
        height=400,
        margin=dict(l=10, r=10, t=40, b=10)
    )

    return fig

# Workload heatmap
def render_workload_heatmap(df_devs):
    """Render the developer workload heatmap"""
    # Create a grid layout for the heatmap
    df_grid = df_devs.copy()
    df_grid['row'] = df_grid.index // 4
    df_grid['col'] = df_grid.index % 4

    # Create custom heatmap with plotly
    fig = go.Figure()

    for _, dev in df_grid.iterrows():
        # Determine color based on load
        if dev['load'] >= 0.8:
            color = '#F56565'  # Red - overloaded
        elif dev['load'] >= 0.6:
            color = '#ECC94B'  # Yellow - moderate
        else:
            color = '#48BB78'  # Green - good

        fig.add_trace(go.Scatter(
            x=[dev['col']],
            y=[dev['row']],
            mode='markers+text',
            marker=dict(
                size=80,
                color=color,
                line=dict(color='#2D3139', width=2)
            ),
            text=f"{dev['name']}<br>{dev['prs_per_week']} PRs/wk",
            textfont=dict(color='white', size=10),
            textposition="middle center",
            hovertemplate=f"<b>{dev['name']}</b><br>" +
                         f"Level: {dev['level']}<br>" +
                         f"PRs/week: {dev['prs_per_week']}<br>" +
                         f"Load: {dev['load']*100:.0f}%<br>" +
                         "<extra></extra>",
            showlegend=False
        ))

    fig.update_layout(
        title={
            'text': "Team Workload Distribution",
            'font': {'size': 18, 'color': '#FFFFFF'}
        },
        xaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-0.5, 3.5]
        ),
        yaxis=dict(
            showgrid=False,
            showticklabels=False,
            zeroline=False,
            range=[-0.5, 2.5]
        ),
        plot_bgcolor='rgba(30, 33, 39, 1)',
        paper_bgcolor='rgba(30, 33, 39, 1)',
        height=400,
        margin=dict(l=10, r=10, t=40, b=10),
        hovermode='closest'
    )

    return fig

# Insights panel
def render_insights():
    """Render the insights panel"""
    st.markdown("""
    <div class="insights-panel">
        <h3 style="color: #48BB78; margin-top: 0;">📊 Key Insights</h3>
        <ul style="color: #E2E8F0; line-height: 1.8;">
            <li><strong>35% of Gmail mentions</strong> reference "review backlog" in subject lines</li>
            <li><strong>Junior velocity -20%</strong> in async reviews (Mon-Thu)</li>
            <li><strong>Review time spikes</strong> on Mondays (avg 2.3 days vs 1.1 days)</li>
            <li><strong>3 juniors overloaded</strong> with 15+ PRs each this week</li>
            <li><strong>Timezone gaps</strong> adding 4-6 hours to review cycles (US-EMEA teams)</li>
        </ul>

        <h4 style="color: #667EEA; margin-top: 1.5rem;">💡 Recommendations</h4>
        <ul style="color: #E2E8F0; line-height: 1.8;">
            <li>Add 1 reviewer on Wednesdays to clear backlog</li>
            <li>Implement pair review sessions for juniors</li>
            <li>Set PR size limits (max 400 lines)</li>
            <li>Enable async-first review guidelines</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Chat interface
def render_chat():
    """Render the AI chat interface"""
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    st.markdown("### 💬 Ask CycleFix AI")

    # Display chat history
    for msg in st.session_state.chat_messages:
        role = msg['role']
        content = msg['content']
        if role == 'user':
            st.markdown(f'<div class="chat-message" style="background: #2D3139;">👤 You: {content}</div>',
                       unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-message" style="background: #1E2127; border-left: 3px solid #667EEA;">🤖 CycleFix AI: {content}</div>',
                       unsafe_allow_html=True)

    # Chat input
    user_input = st.text_input("Ask a question...", key="chat_input",
                               placeholder="e.g., Why is review time so high?")

    if st.button("Send") and user_input:
        st.session_state.chat_messages.append({'role': 'user', 'content': user_input})

        # Generate AI response (simulated)
        if "review" in user_input.lower() and "delay" in user_input.lower():
            response = ("Based on the data, review delays are caused by:<br>"
                       "1. <strong>Junior overload</strong>: 3 juniors handling 18+ PRs/week each<br>"
                       "2. <strong>Timezone gaps</strong>: US-EMEA teams have 4-6 hour delays<br>"
                       "3. <strong>Monday spikes</strong>: 2x more PRs on Mondays<br><br>"
                       "<strong>Suggestion:</strong> Add 1 reviewer on Wed, implement PR size limits (max 400 lines), "
                       "and enable async review guidelines.")
        elif "burnout" in user_input.lower():
            response = ("4 developers are at high burnout risk (>80% load):<br>"
                       "- Junior A, B, G: 15-18 PRs/week each<br>"
                       "- Mid D: 14 PRs/week<br><br>"
                       "<strong>Recommendation:</strong> Redistribute 20% of their PRs to Senior E, F, L who "
                       "have capacity. Expected cycle time reduction: -18%")
        else:
            response = ("I can help you analyze cycle time, review bottlenecks, team workload, and DORA metrics. "
                       "Try asking about specific issues like 'Why is review time high?' or 'How to reduce burnout?'")

        st.session_state.chat_messages.append({'role': 'assistant', 'content': response})
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# Main app
def main():
    # Load data
    df_devs = generate_sample_data()

    # Header
    render_header()

    # Row 1: Key Metrics
    st.markdown("## 📈 Key Metrics")
    render_metrics()

    st.markdown("---")

    # Row 2: Main Visualizations
    st.markdown("## 🔄 Cycle Time Analysis")
    col1, col2 = st.columns([3, 2])

    with col1:
        fig_sankey = render_cycle_funnel()
        st.plotly_chart(fig_sankey, use_container_width=True)

        # Drilldown option
        if st.button("📋 View PR Details Table"):
            st.info("Interactive PR drill-down table coming soon - will show assignee, date, status, and stage details")

    with col2:
        fig_heatmap = render_workload_heatmap(df_devs)
        st.plotly_chart(fig_heatmap, use_container_width=True)

        # Simulation option
        if st.button("⚡ Simulate Workload Rebalance"):
            st.success("Simulation: Redistributing 20% of Junior workload to Seniors → Expected cycle time: -18% (6.7 days)")
            st.session_state.simulated_data = True

    st.markdown("---")

    # Row 3: Insights and Chat
    st.markdown("## 💡 Insights & AI Assistant")
    col1, col2 = st.columns([1, 1])

    with col1:
        render_insights()

    with col2:
        render_chat()

    st.markdown("---")

    # Action buttons
    st.markdown("## ⚡ Quick Actions")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("📢 Send Slack Alert"):
            st.success("Slack alert sent to #engineering channel")

    with col2:
        if st.button("📄 Export PDF Report"):
            st.info("PDF export feature coming soon")

    with col3:
        if st.button("🎯 View All Recommendations"):
            st.info("Detailed recommendations panel coming soon")

    with col4:
        if st.button("🔄 Refresh Data"):
            st.cache_data.clear()
            st.rerun()

if __name__ == "__main__":
    main()

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from textblob import TextBlob
from collections import Counter
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import LatentDirichletAllocation

# Vanderbilt University Theme Colors
VANDY_GOLD = '#CFAE70'
VANDY_BLACK = '#000000'
VANDY_GOLD_DARK = '#866D4B'
VANDY_GOLD_LIGHT = '#F0E6D2'

# Color palette for ratings
RATING_COLORS = {
    'Very Satisfied': '#CFAE70',
    'Satisfied': '#E6D4A3',
    'Neutral': '#9E9E9E',
    'Dissatisfied': '#FFB74D',
    'Very Dissatisfied': '#FF6F00'
}

# Set page configuration
st.set_page_config(
    page_title="Summer to Fall Transition Dashboard",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Vanderbilt theme
st.markdown(f"""
    <style>
    .main {{
        background-color: #FFFFFF;
    }}
    .stApp {{
        background-color: #FFFFFF;
    }}
    h1 {{
        color: {VANDY_BLACK};
        font-family: 'Helvetica Neue', sans-serif;
        border-bottom: 3px solid {VANDY_GOLD};
        padding-bottom: 10px;
    }}
    h2 {{
        color: {VANDY_GOLD_DARK};
        font-family: 'Helvetica Neue', sans-serif;
    }}
    h3 {{
        color: {VANDY_BLACK};
        font-family: 'Helvetica Neue', sans-serif;
    }}
    .stMetric {{
        background-color: {VANDY_GOLD_LIGHT};
        padding: 15px;
        border-radius: 5px;
        border: 2px solid {VANDY_GOLD};
    }}
    </style>
    """, unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and process the survey data"""
    df = pd.read_excel('Summer to Fall Transition & Fall Opening - Process Improvement Survey(1-12).xlsx')
    return df

def convert_rating_to_score(rating):
    """Convert text ratings to numerical scores"""
    rating_map = {
        'Very Satisfied': 5,
        'Satisfied': 4,
        'Neutral': 3,
        'Dissatisfied': 2,
        'Very Dissatisfied': 1
    }
    return rating_map.get(rating, 0)

def get_rating_columns(df):
    """Extract rating columns from the dataframe"""
    rating_cols = [col for col in df.columns if any(keyword in col for keyword in
                   ['Summer to Fall - ', 'Efficiency & Effectiveness', '(Summer Housing Only)'])]
    exclude_keywords = ['challenging', 'effective', 'changes', 'comments', 'suggestions', 'unnecessary', 'redundant']
    rating_cols = [col for col in rating_cols if not any(keyword in col.lower() for keyword in exclude_keywords)]
    return rating_cols

def get_sentiment_score(text):
    """Calculate sentiment score for text"""
    if pd.isna(text) or not isinstance(text, str) or len(text) < 5:
        return 0
    blob = TextBlob(text)
    return blob.sentiment.polarity

def extract_keywords(text_list, top_n=15):
    """Extract top keywords from text using TF-IDF"""
    if not text_list:
        return []

    # Clean and filter text
    clean_texts = [str(text).lower() for text in text_list if isinstance(text, str) and len(str(text)) > 5]

    if not clean_texts:
        return []

    # Custom stop words
    stop_words = ['the', 'and', 'for', 'with', 'this', 'that', 'from', 'would', 'could', 'should',
                  'have', 'has', 'had', 'been', 'was', 'were', 'are', 'will', 'can', 'may', 'much',
                  'more', 'very', 'some', 'any', 'all', 'not', 'but', 'also', 'too', 'such']

    try:
        vectorizer = TfidfVectorizer(max_features=top_n, stop_words=stop_words, ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform(clean_texts)
        feature_names = vectorizer.get_feature_names_out()

        # Get average TF-IDF scores
        avg_scores = np.asarray(tfidf_matrix.mean(axis=0)).flatten()
        keyword_scores = sorted(zip(feature_names, avg_scores), key=lambda x: x[1], reverse=True)

        return keyword_scores[:top_n]
    except:
        return []

def create_wordcloud_figure(text_list, title):
    """Create word cloud visualization"""
    if not text_list:
        return None

    # Combine all text
    text = ' '.join([str(t) for t in text_list if isinstance(t, str) and len(str(t)) > 5])

    if len(text) < 10:
        return None

    # Create word cloud
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        colormap='YlOrBr',
        max_words=50,
        relative_scaling=0.5,
        min_font_size=10
    ).generate(text)

    # Create matplotlib figure
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title(title, fontsize=16, color=VANDY_BLACK, pad=20)
    plt.tight_layout(pad=0)

    return fig

def create_sentiment_analysis_chart(df):
    """Create sentiment analysis visualization"""
    comment_cols = [
        'What changes would you suggest to improve the "Summer to Fall Transition"?',
        'Do you have any additional comments or suggestions?',
        'Which part(s) of the "Summer Housing to Fall Transition" did you find most challenging?',
        'Which part(s) of the "Summer to Fall Transition" did you find most effective?'
    ]

    sentiment_data = []

    for col_name in comment_cols:
        matching_cols = [col for col in df.columns if col_name in col]

        for col in matching_cols:
            comments = df[col].dropna().tolist()

            for comment in comments:
                if isinstance(comment, str) and len(comment) > 5:
                    sentiment = get_sentiment_score(comment)

                    # Categorize sentiment
                    if sentiment > 0.1:
                        category = 'Positive'
                    elif sentiment < -0.1:
                        category = 'Negative'
                    else:
                        category = 'Neutral'

                    # Simplify column label
                    if 'challenging' in col_name.lower():
                        col_label = 'Challenges'
                    elif 'effective' in col_name.lower():
                        col_label = 'Effective Areas'
                    elif 'changes' in col_name.lower():
                        col_label = 'Suggestions'
                    else:
                        col_label = 'General Comments'

                    sentiment_data.append({
                        'Category': col_label,
                        'Sentiment': category,
                        'Score': sentiment,
                        'Comment': comment[:100]
                    })

    if not sentiment_data:
        return None

    df_sentiment = pd.DataFrame(sentiment_data)

    # Create grouped bar chart
    sentiment_counts = df_sentiment.groupby(['Category', 'Sentiment']).size().reset_index(name='Count')

    fig = px.bar(
        sentiment_counts,
        x='Category',
        y='Count',
        color='Sentiment',
        color_discrete_map={'Positive': VANDY_GOLD, 'Neutral': '#9E9E9E', 'Negative': '#FF6F00'},
        barmode='group',
        title='Sentiment Analysis of Open-Ended Feedback'
    )

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK},
        title_font={'size': 24, 'color': VANDY_BLACK},
        height=400
    )

    return fig, df_sentiment

def create_correlation_heatmap(df):
    """Create correlation heatmap between different metrics"""
    rating_cols = get_rating_columns(df)

    # Create numerical data
    score_data = {}
    for col in rating_cols:
        scores = df[col].apply(convert_rating_to_score)
        short_name = col.replace('Summer to Fall - ', '').replace('(Summer Housing Only) - ', 'SH: ')
        if len(short_name) > 35:
            short_name = short_name[:32] + '...'
        score_data[short_name] = scores

    df_scores = pd.DataFrame(score_data)

    # Calculate correlation
    corr_matrix = df_scores.corr()

    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.index,
        colorscale=[[0, '#FF6F00'], [0.5, '#FFFFFF'], [1, VANDY_GOLD]],
        zmid=0,
        text=np.round(corr_matrix.values, 2),
        texttemplate='%{text}',
        textfont={"size": 8},
        hoverongaps=False,
        hovertemplate='<b>%{y}</b> vs <b>%{x}</b><br>Correlation: %{z:.2f}<extra></extra>'
    ))

    fig.update_layout(
        title={
            'text': 'Process Correlation Matrix',
            'font': {'size': 24, 'color': VANDY_BLACK}
        },
        xaxis={'tickangle': -45, 'tickfont': {'size': 9}},
        yaxis={'tickfont': {'size': 9}},
        height=max(600, len(corr_matrix) * 20),
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK}
    )

    return fig

def create_priority_matrix(df):
    """Create priority matrix based on satisfaction and response variance"""
    rating_cols = get_rating_columns(df)

    priority_data = []

    for col in rating_cols:
        scores = df[col].apply(convert_rating_to_score)
        scores = scores[scores > 0]

        if len(scores) > 0:
            avg_score = scores.mean()
            variance = scores.std()
            response_count = len(scores)

            short_name = col.replace('Summer to Fall - ', '').replace('(Summer Housing Only) - ', '')
            if len(short_name) > 50:
                short_name = short_name[:47] + '...'

            # Calculate priority (lower satisfaction + higher variance = higher priority)
            priority_score = (5 - avg_score) * (1 + variance)

            priority_data.append({
                'Process': short_name,
                'Average Satisfaction': avg_score,
                'Consistency (Inverse Std)': 5 - variance if variance > 0 else 5,
                'Priority Score': priority_score,
                'Responses': response_count
            })

    df_priority = pd.DataFrame(priority_data)

    # Create scatter plot
    fig = px.scatter(
        df_priority,
        x='Consistency (Inverse Std)',
        y='Average Satisfaction',
        size='Responses',
        color='Priority Score',
        hover_data=['Process', 'Responses'],
        color_continuous_scale=[[0, VANDY_GOLD], [0.5, '#FFB74D'], [1, '#FF6F00']],
        title='Priority Matrix: Satisfaction vs Consistency'
    )

    # Add quadrant lines
    fig.add_hline(y=3.5, line_dash="dash", line_color="gray", opacity=0.5)
    fig.add_vline(x=3.5, line_dash="dash", line_color="gray", opacity=0.5)

    # Add annotations for quadrants
    fig.add_annotation(x=4.5, y=4.5, text="Maintain", showarrow=False,
                       font=dict(size=12, color=VANDY_GOLD_DARK), opacity=0.7)
    fig.add_annotation(x=2.5, y=4.5, text="Monitor", showarrow=False,
                       font=dict(size=12, color=VANDY_GOLD_DARK), opacity=0.7)
    fig.add_annotation(x=4.5, y=2.5, text="Improve", showarrow=False,
                       font=dict(size=12, color=VANDY_GOLD_DARK), opacity=0.7)
    fig.add_annotation(x=2.5, y=2.5, text="Priority Action", showarrow=False,
                       font=dict(size=12, color='red'), opacity=0.7)

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK},
        title_font={'size': 24, 'color': VANDY_BLACK},
        height=600,
        xaxis={'range': [0, 6], 'title': 'Consistency (Lower variation = better)'},
        yaxis={'range': [0, 6], 'title': 'Average Satisfaction Score'}
    )

    return fig, df_priority

def create_theme_analysis(df):
    """Extract and visualize common themes from feedback"""
    comment_cols = [
        ('What changes would you suggest to improve the "Summer to Fall Transition"?', 'Suggestions'),
        ('Which part(s) of the "Summer Housing to Fall Transition" did you find most challenging?', 'Challenges'),
        ('Which part(s) of the "Summer to Fall Transition" did you find most effective?', 'Effective')
    ]

    theme_data = []

    for col_name, label in comment_cols:
        matching_cols = [col for col in df.columns if col_name in col]

        for col in matching_cols:
            comments = df[col].dropna().tolist()

            # Extract keywords
            keywords = extract_keywords(comments, top_n=10)

            for keyword, score in keywords:
                theme_data.append({
                    'Category': label,
                    'Keyword': keyword,
                    'Importance': score * 100
                })

    if not theme_data:
        return None

    df_themes = pd.DataFrame(theme_data)

    # Create grouped bar chart
    fig = px.bar(
        df_themes,
        x='Importance',
        y='Keyword',
        color='Category',
        orientation='h',
        color_discrete_map={'Suggestions': VANDY_GOLD, 'Challenges': '#FF6F00', 'Effective': VANDY_GOLD_DARK},
        title='Key Themes in Feedback (TF-IDF Analysis)',
        barmode='group'
    )

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK},
        title_font={'size': 24, 'color': VANDY_BLACK},
        height=500,
        xaxis_title='Importance Score',
        yaxis_title=''
    )

    return fig

def create_overall_satisfaction_chart(df):
    """Create overall satisfaction distribution chart"""
    rating_cols = get_rating_columns(df)
    all_ratings = []
    for col in rating_cols:
        all_ratings.extend(df[col].dropna().tolist())

    rating_counts = pd.Series(all_ratings).value_counts()

    fig = go.Figure(data=[
        go.Bar(
            x=rating_counts.index,
            y=rating_counts.values,
            marker_color=[RATING_COLORS.get(rating, VANDY_GOLD) for rating in rating_counts.index],
            text=rating_counts.values,
            textposition='auto',
            hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
        )
    ])

    fig.update_layout(
        title={'text': 'Overall Satisfaction Distribution', 'font': {'size': 24, 'color': VANDY_BLACK}},
        xaxis_title='Rating',
        yaxis_title='Number of Responses',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK},
        height=400,
        xaxis={'categoryorder': 'array',
               'categoryarray': ['Very Satisfied', 'Satisfied', 'Neutral', 'Dissatisfied', 'Very Dissatisfied']}
    )

    return fig

def create_category_heatmap(df):
    """Create heatmap showing satisfaction by category"""
    rating_cols = get_rating_columns(df)
    category_scores = {}

    for col in rating_cols:
        scores = df[col].apply(convert_rating_to_score)
        avg_score = scores[scores > 0].mean()
        if not pd.isna(avg_score):
            short_name = col.replace('Summer to Fall - ', '').replace('(Summer Housing Only) - ', 'SH: ')
            if len(short_name) > 50:
                short_name = short_name[:47] + '...'
            category_scores[short_name] = avg_score

    sorted_categories = sorted(category_scores.items(), key=lambda x: x[1], reverse=True)
    categories = [item[0] for item in sorted_categories]
    scores = [item[1] for item in sorted_categories]

    colors = ['#FF6F00' if score < 2.5 else '#FFB74D' if score < 3.5 else '#E6D4A3' if score < 4 else '#CFAE70'
              for score in scores]

    fig = go.Figure(data=[
        go.Bar(
            y=categories,
            x=scores,
            orientation='h',
            marker_color=colors,
            text=[f'{score:.2f}' for score in scores],
            textposition='auto',
            hovertemplate='<b>%{y}</b><br>Average Score: %{x:.2f}<extra></extra>'
        )
    ])

    fig.update_layout(
        title={'text': 'Average Satisfaction by Process Category', 'font': {'size': 24, 'color': VANDY_BLACK}},
        xaxis_title='Average Score (1-5)',
        yaxis_title='',
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK, 'size': 10},
        height=max(600, len(categories) * 25),
        xaxis={'range': [0, 5]}
    )

    return fig

def create_efficiency_effectiveness_chart(df):
    """Create chart for efficiency and effectiveness questions"""
    efficiency_cols = [col for col in df.columns if 'Efficiency & Effectiveness' in col]

    data = []
    for col in efficiency_cols:
        rating_counts = df[col].value_counts()

        if 'efficiently' in col.lower():
            label = 'Completed Tasks Efficiently'
        elif 'clear understanding' in col.lower():
            label = 'Clear Understanding of Expectations'
        else:
            label = col.replace('Efficiency & Effectiveness - ', '')[:50]

        for rating, count in rating_counts.items():
            data.append({'Category': label, 'Rating': rating, 'Count': count})

    df_plot = pd.DataFrame(data)

    fig = px.bar(
        df_plot,
        x='Category',
        y='Count',
        color='Rating',
        color_discrete_map=RATING_COLORS,
        barmode='group',
        title='Efficiency & Effectiveness Assessment'
    )

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font={'color': VANDY_BLACK},
        title_font={'size': 24, 'color': VANDY_BLACK},
        height=400
    )

    return fig

def create_challenging_areas_chart(df):
    """Create chart showing most challenging areas"""
    challenging_cols = [col for col in df.columns if 'challenging' in col.lower()]

    all_challenges = []
    for col in challenging_cols:
        challenges = df[col].dropna().tolist()
        for challenge in challenges:
            if isinstance(challenge, str) and len(challenge) > 5:
                all_challenges.append(challenge)

    if all_challenges:
        challenge_counts = pd.Series(all_challenges).value_counts().head(10)

        fig = go.Figure(data=[
            go.Bar(
                y=challenge_counts.index,
                x=challenge_counts.values,
                orientation='h',
                marker_color=VANDY_GOLD_DARK,
                text=challenge_counts.values,
                textposition='auto',
                hovertemplate='<b>%{y}</b><br>Mentions: %{x}<extra></extra>'
            )
        ])

        fig.update_layout(
            title={'text': 'Top Challenging Areas (by mentions)', 'font': {'size': 24, 'color': VANDY_BLACK}},
            xaxis_title='Number of Mentions',
            yaxis_title='',
            plot_bgcolor='white',
            paper_bgcolor='white',
            font={'color': VANDY_BLACK},
            height=400
        )

        return fig
    return None

def create_effective_areas_chart(df):
    """Create chart showing most effective areas"""
    effective_cols = [col for col in df.columns if 'effective' in col.lower() and 'effectiveness' not in col.lower()]

    all_effective = []
    for col in effective_cols:
        effective = df[col].dropna().tolist()
        for item in effective:
            if isinstance(item, str) and len(item) > 5:
                all_effective.append(item)

    if all_effective:
        effective_counts = pd.Series(all_effective).value_counts().head(10)

        fig = go.Figure(data=[
            go.Bar(
                y=effective_counts.index,
                x=effective_counts.values,
                orientation='h',
                marker_color=VANDY_GOLD,
                text=effective_counts.values,
                textposition='auto',
                hovertemplate='<b>%{y}</b><br>Mentions: %{x}<extra></extra>'
            )
        ])

        fig.update_layout(
            title={'text': 'Top Effective Areas (by mentions)', 'font': {'size': 24, 'color': VANDY_BLACK}},
            xaxis_title='Number of Mentions',
            yaxis_title='',
            plot_bgcolor='white',
            paper_bgcolor='white',
            font={'color': VANDY_BLACK},
            height=400
        )

        return fig
    return None

def create_key_metrics(df):
    """Calculate key metrics"""
    rating_cols = get_rating_columns(df)

    all_scores = []
    for col in rating_cols:
        scores = df[col].apply(convert_rating_to_score)
        all_scores.extend(scores[scores > 0].tolist())

    avg_satisfaction = np.mean(all_scores) if all_scores else 0
    total_responses = len(df)
    satisfied_count = sum(1 for score in all_scores if score >= 4)
    satisfaction_rate = (satisfied_count / len(all_scores) * 100) if all_scores else 0
    dissatisfied_count = sum(1 for score in all_scores if score <= 2)
    dissatisfaction_rate = (dissatisfied_count / len(all_scores) * 100) if all_scores else 0

    return {
        'avg_satisfaction': avg_satisfaction,
        'total_responses': total_responses,
        'satisfaction_rate': satisfaction_rate,
        'dissatisfaction_rate': dissatisfaction_rate
    }

# Main dashboard
def main():
    # Header
    st.markdown(f"""
        <div style='background-color: {VANDY_BLACK}; padding: 20px; margin-bottom: 30px;'>
            <h1 style='color: {VANDY_GOLD}; text-align: center; border: none; margin: 0;'>
                Summer to Fall Transition & Fall Opening Dashboard
            </h1>
            <p style='color: white; text-align: center; font-size: 18px; margin: 10px 0 0 0;'>
                Vanderbilt University Housing & Residential Education
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Load data
    df = load_data()

    # Sidebar
    st.sidebar.image("Primary.png", width=200)
    st.sidebar.markdown("---")
    st.sidebar.header("Dashboard Navigation")

    view = st.sidebar.radio(
        "Select View:",
        ["Overview", "Detailed Analysis", "Trends & Insights", "Process Categories", "Feedback & Comments"]
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
        **Survey Information**
        - Total Responses: {len(df)}
        - Survey Period: 2024-2025
        - Department: HRE
    """)

    # Key Metrics
    metrics = create_key_metrics(df)

    if view == "Overview":
        st.header("📊 Executive Summary")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                label="Average Satisfaction",
                value=f"{metrics['avg_satisfaction']:.2f}/5.0",
                delta=f"{((metrics['avg_satisfaction']/5)*100):.1f}%"
            )

        with col2:
            st.metric(
                label="Total Responses",
                value=metrics['total_responses']
            )

        with col3:
            st.metric(
                label="Satisfaction Rate",
                value=f"{metrics['satisfaction_rate']:.1f}%",
                delta="Satisfied or Very Satisfied"
            )

        with col4:
            st.metric(
                label="Needs Improvement",
                value=f"{metrics['dissatisfaction_rate']:.1f}%",
                delta="Dissatisfied or Very Dissatisfied",
                delta_color="inverse"
            )

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            fig1 = create_overall_satisfaction_chart(df)
            st.plotly_chart(fig1, use_container_width=True)

        with col2:
            fig2 = create_efficiency_effectiveness_chart(df)
            st.plotly_chart(fig2, use_container_width=True)

    elif view == "Detailed Analysis":
        st.header("🔍 Detailed Analysis")

        fig = create_category_heatmap(df)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            fig_challenging = create_challenging_areas_chart(df)
            if fig_challenging:
                st.plotly_chart(fig_challenging, use_container_width=True)

        with col2:
            fig_effective = create_effective_areas_chart(df)
            if fig_effective:
                st.plotly_chart(fig_effective, use_container_width=True)

    elif view == "Trends & Insights":
        st.header("📈 Trends & Insights Analysis")

        # Priority Matrix
        st.subheader("**Priority Matrix**")
        st.markdown("""
        This matrix helps identify which processes need immediate attention:
        - **Priority Action** (bottom-left): Low satisfaction + low consistency → urgent improvement needed
        - **Improve** (bottom-right): Low satisfaction + high consistency → systematic issues
        - **Monitor** (top-left): High satisfaction + low consistency → needs stability
        - **Maintain** (top-right): High satisfaction + high consistency → keep doing well
        """)

        fig_priority, df_priority = create_priority_matrix(df)
        st.plotly_chart(fig_priority, use_container_width=True)

        # Show top priorities
        st.subheader("**Top Priority Areas**")
        top_priorities = df_priority.nsmallest(5, 'Average Satisfaction')[['Process', 'Average Satisfaction', 'Consistency (Inverse Std)', 'Responses']]
        st.dataframe(top_priorities, use_container_width=True)

        st.markdown("---")

        # Correlation Analysis
        st.subheader("**Process Correlation Analysis**")
        st.markdown("This heatmap shows which processes are correlated with each other. High correlation suggests interdependencies.")

        fig_corr = create_correlation_heatmap(df)
        st.plotly_chart(fig_corr, use_container_width=True)

        st.markdown("---")

        # Sentiment Analysis
        st.subheader("**Sentiment Analysis**")
        result = create_sentiment_analysis_chart(df)
        if result:
            fig_sentiment, df_sentiment = result
            st.plotly_chart(fig_sentiment, use_container_width=True)

            # Show sentiment breakdown
            col1, col2, col3 = st.columns(3)

            with col1:
                positive_pct = (len(df_sentiment[df_sentiment['Sentiment'] == 'Positive']) / len(df_sentiment) * 100)
                st.metric("Positive Sentiment", f"{positive_pct:.1f}%")

            with col2:
                neutral_pct = (len(df_sentiment[df_sentiment['Sentiment'] == 'Neutral']) / len(df_sentiment) * 100)
                st.metric("Neutral Sentiment", f"{neutral_pct:.1f}%")

            with col3:
                negative_pct = (len(df_sentiment[df_sentiment['Sentiment'] == 'Negative']) / len(df_sentiment) * 100)
                st.metric("Negative Sentiment", f"{negative_pct:.1f}%")

        st.markdown("---")

        # Theme Analysis
        st.subheader("**Key Themes in Feedback**")
        st.markdown("Top keywords and phrases extracted using TF-IDF analysis")

        fig_themes = create_theme_analysis(df)
        if fig_themes:
            st.plotly_chart(fig_themes, use_container_width=True)

        st.markdown("---")

        # Word Clouds
        st.subheader("**Word Cloud Visualizations**")

        col1, col2 = st.columns(2)

        with col1:
            # Challenges word cloud
            challenging_cols = [col for col in df.columns if 'challenging' in col.lower()]
            all_challenges = []
            for col in challenging_cols:
                all_challenges.extend(df[col].dropna().tolist())

            fig_wc_challenges = create_wordcloud_figure(all_challenges, "Most Challenging Areas")
            if fig_wc_challenges:
                st.pyplot(fig_wc_challenges)

        with col2:
            # Suggestions word cloud
            suggestion_cols = [col for col in df.columns if 'changes' in col.lower() or 'suggestions' in col.lower()]
            all_suggestions = []
            for col in suggestion_cols:
                all_suggestions.extend(df[col].dropna().tolist())

            fig_wc_suggestions = create_wordcloud_figure(all_suggestions, "Improvement Suggestions")
            if fig_wc_suggestions:
                st.pyplot(fig_wc_suggestions)

    elif view == "Process Categories":
        st.header("📋 Process Category Breakdown")

        rating_cols = get_rating_columns(df)

        categories = {
            'Key Management': [col for col in rating_cols if 'Key' in col],
            'Room Inspections': [col for col in rating_cols if 'Inspection' in col or 'Room' in col],
            'Housing Assignments': [col for col in rating_cols if 'Assignment' in col or 'Housing' in col],
            'Staffing': [col for col in rating_cols if 'Staff' in col],
            'Timeline & Communications': [col for col in rating_cols if 'Timeline' in col or 'Communication' in col or 'Notification' in col],
            'Other Processes': [col for col in rating_cols if col not in sum([
                [c for c in rating_cols if 'Key' in c],
                [c for c in rating_cols if 'Inspection' in c or 'Room' in c],
                [c for c in rating_cols if 'Assignment' in c or 'Housing' in c],
                [c for c in rating_cols if 'Staff' in c],
                [c for c in rating_cols if 'Timeline' in c or 'Communication' in c or 'Notification' in c]
            ], [])]
        }

        for category, cols in categories.items():
            if cols:
                st.subheader(f"**{category}**")

                category_data = []
                for col in cols:
                    scores = df[col].apply(convert_rating_to_score)
                    avg_score = scores[scores > 0].mean()

                    short_name = col.replace('Summer to Fall - ', '').replace('(Summer Housing Only) - ', '')

                    category_data.append({
                        'Process': short_name[:60],
                        'Average Score': avg_score,
                        'Responses': scores[scores > 0].count()
                    })

                df_category = pd.DataFrame(category_data).sort_values('Average Score', ascending=False)

                fig = go.Figure(data=[
                    go.Bar(
                        x=df_category['Process'],
                        y=df_category['Average Score'],
                        marker_color=VANDY_GOLD,
                        text=[f'{score:.2f}' for score in df_category['Average Score']],
                        textposition='auto',
                        hovertemplate='<b>%{x}</b><br>Average Score: %{y:.2f}<extra></extra>'
                    )
                ])

                fig.update_layout(
                    title=f'{category} - Average Satisfaction Scores',
                    yaxis_title='Average Score (1-5)',
                    xaxis_title='',
                    plot_bgcolor='white',
                    paper_bgcolor='white',
                    font={'color': VANDY_BLACK},
                    height=400,
                    yaxis={'range': [0, 5]},
                    xaxis_tickangle=-45
                )

                st.plotly_chart(fig, use_container_width=True)
                st.markdown("---")

    elif view == "Feedback & Comments":
        st.header("💬 Open-Ended Feedback")

        comment_cols = [
            ('What changes would you suggest to improve the "Summer to Fall Transition"?',
             'Suggested Improvements'),
            ('Do you have any additional comments or suggestions?',
             'Additional Comments'),
            ('Are there any steps in the "Summer to Fall Transition" you feel are unnecessary or redundant? ',
             'Unnecessary/Redundant Steps')
        ]

        for col_name, display_name in comment_cols:
            matching_cols = [col for col in df.columns if col_name in col]

            if matching_cols:
                st.subheader(f"**{display_name}**")

                comments = []
                for col in matching_cols:
                    comments.extend(df[col].dropna().tolist())

                if comments:
                    for i, comment in enumerate(comments, 1):
                        if isinstance(comment, str) and len(comment) > 5:
                            # Calculate sentiment
                            sentiment = get_sentiment_score(comment)
                            sentiment_label = "🟢 Positive" if sentiment > 0.1 else "🔴 Negative" if sentiment < -0.1 else "⚪ Neutral"

                            st.markdown(f"""
                                <div style='background-color: {VANDY_GOLD_LIGHT}; padding: 15px;
                                     margin: 10px 0; border-left: 4px solid {VANDY_GOLD}; border-radius: 5px;'>
                                    <strong>Response {i}</strong> | <em>{sentiment_label}</em><br>
                                    {comment}
                                </div>
                            """, unsafe_allow_html=True)
                else:
                    st.info("No responses for this question.")

                st.markdown("---")

if __name__ == "__main__":
    main()

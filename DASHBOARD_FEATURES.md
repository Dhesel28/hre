# Dashboard Features & Visualizations

## Vanderbilt Theme Colors

The dashboard incorporates Vanderbilt University's official brand colors:
- **Primary Gold**: #CFAE70
- **Dark Gold**: #866D4B
- **Light Gold**: #F0E6D2
- **Black**: #000000

## Dashboard Sections

### 1. Overview Tab 📊

**Key Metrics Cards:**
- Average Satisfaction Score (1-5 scale)
- Total Survey Responses
- Satisfaction Rate (% of positive responses)
- Needs Improvement Rate (% of negative responses)

**Visualizations:**
- **Overall Satisfaction Distribution**: Bar chart showing count of each rating level
  - Color-coded by rating (gold for positive, orange/red for negative)
- **Efficiency & Effectiveness Assessment**: Grouped bar chart comparing efficiency metrics
  - Shows responses for "Completed Tasks Efficiently" vs "Clear Understanding of Expectations"

### 2. Detailed Analysis Tab 🔍

**Visualizations:**
- **Average Satisfaction by Process Category**: Horizontal bar chart
  - All process categories ranked by satisfaction score
  - Color gradient from red (low) to gold (high)
  - Shows categories like:
    - Key Management processes
    - Room Inspections
    - Housing Assignments
    - Timeline & Communications
    - Staffing
    - Facilities Support

- **Top Challenging Areas**: Horizontal bar chart
  - Most frequently mentioned challenges from open-ended responses
  - Displayed in dark gold

- **Top Effective Areas**: Horizontal bar chart
  - Most frequently mentioned effective processes
  - Displayed in bright gold

### 3. Process Categories Tab 📋

Detailed breakdown charts for each major category:

**Key Management**
- Key delivery deadlines
- Key order process expectations
- Key reconciliation processes
- New key delivery

**Room Inspections**
- Timeline for room inspections
- Room inspection forms
- Room inspection process

**Housing Assignments**
- Housing assignments communications
- Assignment timelines
- Transition list delivery

**Staffing**
- Staffing levels and support
- Staff assignments and communications
- Opening day staff assignments

**Timeline & Communications**
- Early arrival notifications
- Operations calendar notifications
- Transition timeline
- AUS Electronic Rosters

**Other Processes**
- Summer to Fall Transition Presentation
- Operations Playbook
- Facilities support
- Student damage billing

Each category shows:
- Bar chart of average satisfaction scores for each process
- Number of responses per process
- Scores on 1-5 scale with color coding

### 4. Feedback & Comments Tab 💬

**Open-Ended Responses:**
- **Suggested Improvements**: All suggestions for enhancing the transition process
- **Additional Comments**: General feedback and observations
- **Unnecessary/Redundant Steps**: Processes that respondents feel could be eliminated

Each comment is displayed in a styled card with:
- Light gold background
- Gold left border
- Response numbering
- Full text of feedback

## Interactive Features

- **Sidebar Navigation**: Easy switching between dashboard views
- **Hover Details**: All charts show detailed information on hover
- **Responsive Design**: Adapts to different screen sizes
- **Sortable Data**: Charts automatically sort by relevance
- **Color-Coded Ratings**: Visual hierarchy using Vanderbilt colors

## Data Insights Provided

1. **Overall Sentiment**: Quick view of general satisfaction levels
2. **Process Performance**: Which areas are working well vs. need improvement
3. **Priority Areas**: Identifies top challenges requiring attention
4. **Best Practices**: Highlights effective processes to maintain/replicate
5. **Actionable Feedback**: Direct quotes and suggestions from respondents
6. **Response Coverage**: Shows how many people rated each area

## Technical Details

- Built with Streamlit for real-time interactivity
- Plotly charts for professional, interactive visualizations
- Pandas for data processing and analysis
- Responsive layout with multi-column displays
- Cached data loading for optimal performance

## Usage Tips

1. **Start with Overview** to get the big picture
2. **Use Detailed Analysis** to identify priority areas
3. **Dive into Process Categories** for specific improvement targets
4. **Review Feedback & Comments** for implementation ideas
5. **Export insights** by taking screenshots or notes on key findings

## Color Legend

- 🟨 **Gold/Yellow**: Positive/Satisfied responses
- ⚪ **Gray**: Neutral responses
- 🟧 **Orange**: Somewhat negative responses
- 🟥 **Red**: Very negative responses

---

*Dashboard created for Vanderbilt University Housing & Residential Education*
*Academic Year 2025-2026*

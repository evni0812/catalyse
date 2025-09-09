import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from openai import OpenAI
import io
from docx import Document
from docx.shared import Inches
import base64
from typing import Dict, List, Tuple
import json
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(
    page_title="Catalyse - AI Data Analyse Tool",
    page_icon="🐱",
    layout="wide"
)

def create_copy_button(text_to_copy: str, button_text: str = "📋 Kopieer", key: str = None):
    """Create a button that copies text to clipboard using JavaScript"""
    
    # Clean the key to be a valid JavaScript identifier
    clean_key = key.replace(" ", "_").replace("-", "_").replace(".", "_").replace("(", "").replace(")", "") if key else "default"
    
    # Escape quotes, newlines, and backticks for JavaScript
    escaped_text = text_to_copy.replace('\\', '\\\\').replace('`', '\\`').replace('"', '\\"').replace('\n', '\\n').replace('\r', '\\r')
    
    html_code = f"""
    <div>
        <button onclick="copyToClipboard_{clean_key}()" 
                style="background-color: #ff4b4b; color: white; border: none; 
                       padding: 0.25rem 0.75rem; border-radius: 0.5rem; cursor: pointer;
                       font-size: 0.875rem; margin: 0.25rem 0;">
            {button_text}
        </button>
        <span id="copy-status-{clean_key}" style="margin-left: 10px; color: green; font-size: 0.75rem;"></span>
    </div>
    
    <script>
        function copyToClipboard_{clean_key}() {{
            const textToCopy = `{escaped_text}`;
            
            if (navigator.clipboard) {{
                navigator.clipboard.writeText(textToCopy).then(function() {{
                    document.getElementById('copy-status-{clean_key}').innerHTML = '✅ Gekopieerd!';
                    setTimeout(function() {{
                        document.getElementById('copy-status-{clean_key}').innerHTML = '';
                    }}, 2000);
                }}).catch(function(err) {{
                    console.error('Clipboard copy failed: ', err);
                    fallbackCopyTextToClipboard_{clean_key}(textToCopy);
                }});
            }} else {{
                fallbackCopyTextToClipboard_{clean_key}(textToCopy);
            }}
        }}
        
        function fallbackCopyTextToClipboard_{clean_key}(text) {{
            const textArea = document.createElement("textarea");
            textArea.value = text;
            textArea.style.position = "fixed";
            textArea.style.left = "-999999px";
            textArea.style.top = "-999999px";
            document.body.appendChild(textArea);
            textArea.focus();
            textArea.select();
            
            try {{
                const successful = document.execCommand('copy');
                if (successful) {{
                    document.getElementById('copy-status-{clean_key}').innerHTML = '✅ Gekopieerd!';
                    setTimeout(function() {{
                        document.getElementById('copy-status-{clean_key}').innerHTML = '';
                    }}, 2000);
                }} else {{
                    document.getElementById('copy-status-{clean_key}').innerHTML = '❌ Copy mislukt';
                }}
            }} catch (err) {{
                console.error('Fallback copy failed: ', err);
                document.getElementById('copy-status-{clean_key}').innerHTML = '❌ Copy mislukt';
            }}
            
            document.body.removeChild(textArea);
        }}
    </script>
    """
    
    components.html(html_code, height=50)

def display_rich_summary(category: str, summary: str, response_count: int, token_info: str = ""):
    """Display a beautifully styled summary in a grey container with integrated copy button"""
    
    # Create the copy text
    copy_text = f"Categorie: {category}\nAantal responses: {response_count}\n{f'Token instelling: {token_info}' if token_info else ''}\n\n{summary}"
    clean_key = category.replace(" ", "_").replace("-", "_").replace(".", "_").replace("(", "").replace(")", "")
    
    # Escape text for JavaScript
    escaped_text = copy_text.replace('\\', '\\\\').replace('`', '\\`').replace('"', '\\"').replace('\n', '\\n').replace('\r', '\\r')
    
    # Create beautiful styled container with integrated copy button
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border: 1px solid #dee2e6;
        border-radius: 12px;
        padding: 20px;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        position: relative;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    ">
        <!-- Header with category and copy button -->
        <div style="
            display: flex; 
            justify-content: space-between; 
            align-items: center; 
            margin-bottom: 20px;
            border-bottom: 2px solid #6c757d;
            padding-bottom: 12px;
        ">
            <h3 style="
                margin: 0;
                color: #495057;
                font-size: 1.4em;
                font-weight: 600;
                display: flex;
                align-items: center;
                gap: 10px;
            ">
                🐱 {category}
            </h3>
            <div style="display: flex; align-items: center; gap: 15px;">
                <span style="
                    background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
                    color: white;
                    padding: 6px 14px;
                    border-radius: 20px;
                    font-size: 0.9em;
                    font-weight: 500;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                ">
                    📊 {response_count} responses
                </span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Rich text content in styled markdown
    st.markdown(f"""
    <div style="
        background: white;
        border-radius: 8px;
        padding: 25px;
        margin: -10px 0 20px 0;
        border: 1px solid #e9ecef;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        position: relative;
    ">
        <div style="
            position: absolute;
            top: 15px;
            right: 15px;
        ">
            <button onclick="copyRichSummary_{clean_key}()" style="
                background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 0.85em;
                font-weight: 500;
                box-shadow: 0 2px 6px rgba(40, 167, 69, 0.3);
                transition: all 0.2s ease;
                z-index: 10;
            " onmouseover="this.style.transform='translateY(-2px)'; this.style.boxShadow='0 4px 12px rgba(40, 167, 69, 0.4)'"
               onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 2px 6px rgba(40, 167, 69, 0.3)'">
                📋 Kopieer Samenvatting
            </button>
            <div id="copy-status-rich-{clean_key}" style="
                position: absolute;
                top: 45px;
                right: 0;
                color: #28a745;
                font-size: 0.75em;
                font-weight: 600;
                white-space: nowrap;
            "></div>
        </div>
        
        <div class="summary-content" style="margin-right: 180px;">
{summary}
        </div>
    </div>
    
    <script>
        function copyRichSummary_{clean_key}() {{
            const textToCopy = `{escaped_text}`;
            if (navigator.clipboard) {{
                navigator.clipboard.writeText(textToCopy).then(function() {{
                    document.getElementById('copy-status-rich-{clean_key}').innerHTML = '✅ Gekopieerd!';
                    setTimeout(function() {{
                        document.getElementById('copy-status-rich-{clean_key}').innerHTML = '';
                    }}, 3000);
                }}).catch(function(err) {{
                    console.error('Clipboard copy failed: ', err);
                    fallbackCopyRichSummary_{clean_key}(textToCopy);
                }});
            }} else {{
                fallbackCopyRichSummary_{clean_key}(textToCopy);
            }}
        }}
        
        function fallbackCopyRichSummary_{clean_key}(text) {{
            const textArea = document.createElement("textarea");
            textArea.value = text;
            textArea.style.position = "fixed";
            textArea.style.left = "-999999px";
            textArea.style.top = "-999999px";
            document.body.appendChild(textArea);
            textArea.focus();
            textArea.select();
            
            try {{
                const successful = document.execCommand('copy');
                if (successful) {{
                    document.getElementById('copy-status-rich-{clean_key}').innerHTML = '✅ Gekopieerd!';
                    setTimeout(function() {{
                        document.getElementById('copy-status-rich-{clean_key}').innerHTML = '';
                    }}, 3000);
                }} else {{
                    document.getElementById('copy-status-rich-{clean_key}').innerHTML = '❌ Copy mislukt';
                }}
            }} catch (err) {{
                console.error('Fallback copy failed: ', err);
                document.getElementById('copy-status-rich-{clean_key}').innerHTML = '❌ Copy mislukt';
            }}
            
            document.body.removeChild(textArea);
        }}
    </script>
    """, unsafe_allow_html=True)

def main():
    # Global CSS styling for rich text summaries
    st.markdown("""
    <style>
    /* Rich text styling for better readability */
    .summary-content h1 {
        color: #495057 !important;
        font-size: 1.4em !important;
        border-bottom: 2px solid #dee2e6 !important;
        padding-bottom: 8px !important;
        margin-bottom: 15px !important;
    }
    .summary-content h2 {
        color: #6c757d !important;
        font-size: 1.2em !important;
        margin-top: 20px !important;
        margin-bottom: 12px !important;
        border-left: 4px solid #28a745;
        padding-left: 10px;
        background: rgba(40, 167, 69, 0.05);
        padding: 8px 0 8px 15px;
        border-radius: 0 6px 6px 0;
    }
    .summary-content h3 {
        color: #6c757d !important;
        font-size: 1.1em !important;
        margin-top: 15px !important;
        margin-bottom: 8px !important;
        padding-left: 8px;
        border-left: 3px solid #ffc107;
    }
    .summary-content p {
        line-height: 1.7 !important;
        margin-bottom: 12px !important;
        color: #495057;
    }
    .summary-content strong {
        color: #495057 !important;
        font-weight: 600 !important;
    }
    .summary-content ul, .summary-content ol {
        margin-left: 20px !important;
        margin-bottom: 15px !important;
    }
    .summary-content li {
        margin-bottom: 6px !important;
        line-height: 1.6 !important;
    }
    .summary-content code {
        background: rgba(108, 117, 125, 0.1) !important;
        color: #495057 !important;
        padding: 2px 4px !important;
        border-radius: 3px !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("🐱 Catalyse - AI Data Analyse Tool")
    st.markdown("😺 Upload een CSV of Excel bestand om categorieën te analyseren met GPT-5")
    
    # API Key input
    st.sidebar.header("😽 OpenAI Configuratie")
    api_key = st.sidebar.text_input("OpenAI API Key", type="password", 
                                   help="Voer hier je OpenAI API key in voor GPT-5-nano")
    
    if not api_key:
        st.warning("🙀 Voer eerst je OpenAI API key in de sidebar in om door te gaan.")
        return
    
    # Initialize OpenAI client
    client = OpenAI(api_key=api_key)
    
    # File upload
    uploaded_file = st.file_uploader("CSV of Excel bestand uploaden", type=['csv', 'xlsx'])
    
    if uploaded_file is not None:
        try:
            # Determine file type and read accordingly
            file_extension = uploaded_file.name.split('.')[-1].lower()
            
            if file_extension == 'csv':
                df = pd.read_csv(uploaded_file)
                file_type = "CSV"
            elif file_extension == 'xlsx':
                df = pd.read_excel(uploaded_file)
                file_type = "Excel"
            else:
                st.error("❌ Niet ondersteund bestandstype. Upload een CSV of Excel (.xlsx) bestand.")
                return
            
            st.success(f"😸 {file_type} bestand succesvol geladen! ({len(df)} rijen, {len(df.columns)} kolommen)")
            
            # Show preview
            with st.expander("🐈 Data Preview"):
                st.dataframe(df.head())
            
            # Column selection
            st.header("😼 Kolom Selectie")
            col1, col2 = st.columns(2)
            
            with col1:
                category_column = st.selectbox(
                    "Selecteer de categorie kolom:", 
                    options=df.columns.tolist(),
                    help="Kies de kolom die de categorieën bevat"
                )
            
            with col2:
                response_column = st.selectbox(
                    "Selecteer de response kolom:", 
                    options=df.columns.tolist(),
                    help="Kies de kolom die de tekst responses bevat"
                )
            
            if category_column and response_column:
                if category_column == response_column:
                    st.error("😾 Selecteer verschillende kolommen voor categorieën en responses.")
                    return
                
                # Show category distribution
                show_category_distribution(df, category_column)
                
                # Category selection
                categories = df[category_column].unique().tolist()
                categories = [cat for cat in categories if pd.notna(cat)]  # Remove NaN values
                
                st.header("😻 Analyse Configuratie")
                
                selected_categories = st.multiselect(
                    "Selecteer categorieën om te analyseren:",
                    options=categories,
                    default=categories,  # All categories selected by default
                    help="Kies welke categorieën je wilt laten analyseren"
                )
                
                # Token length selection
                st.subheader("🐈‍⬛ Samenvatting Lengte")
                col_token1, col_token2 = st.columns([2, 1])
                
                with col_token1:
                    token_option = st.radio(
                        "Kies de gewenste lengte van de samenvattingen:",
                        options=["Kort", "Middel", "Lang", "Custom"],
                        index=1,  # Default to "Middel"
                        horizontal=True,
                        help="Bepaalt hoeveel tokens GPT-5-nano mag gebruiken voor elke samenvatting\n\n• Kort: Snelle overzichten\n• Middel: Uitgebalanceerd detail\n• Lang: Uitgebreide analyse\n• Custom: Eigen instelling"
                    )
                
                with col_token2:
                    if token_option == "Custom":
                        custom_tokens = st.number_input(
                            "Max tokens:",
                            min_value=500,
                            max_value=10000,
                            value=2000,
                            step=100,
                            help="Voer het gewenste aantal tokens in (500-10000)"
                        )
                    else:
                        # Show the token values for the selected option
                        token_values = {"Kort": 1000, "Middel": 2000, "Lang": 3500}
                        st.metric("Max Tokens", token_values[token_option])
                
                # Determine final token count
                if token_option == "Custom":
                    max_tokens = custom_tokens
                else:
                    token_mapping = {"Kort": 1000, "Middel": 2000, "Lang": 3500}
                    max_tokens = token_mapping[token_option]
                
                # Custom instructions
                use_custom_instructions = st.checkbox("😽 Custom instructions gebruiken")
                custom_instructions = ""
                if use_custom_instructions:
                    custom_instructions = st.text_area(
                        "Custom instructions:",
                        placeholder="Voeg hier je specifieke instructies toe voor de analyse...",
                        help="Deze instructies worden toegevoegd aan elke API call"
                    )
                
                # Analysis button
                if st.button("🐱 Analyseren", type="primary"):
                    if not selected_categories:
                        st.error("😾 Selecteer minimaal één categorie om te analyseren.")
                        return
                    
                    # Clear previous results when starting new analysis
                    if 'has_results' in st.session_state:
                        st.session_state['has_results'] = False
                        st.session_state['analysis_results'] = {}
                    
                    analyze_categories(
                        df, category_column, response_column, 
                        selected_categories, client, custom_instructions, max_tokens
                    )
                
                # Always show download section if results exist in session state
                show_download_section()
        
        except Exception as e:
            st.error(f"😾 Fout bij het laden van het bestand: {str(e)}")

def show_category_distribution(df: pd.DataFrame, category_column: str):
    """Show category distribution with donut chart and frequency table"""
    st.header("😹 Categorie Verdeling")
    
    # Calculate category counts
    category_counts = df[category_column].value_counts()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Donut chart
        fig = px.pie(
            values=category_counts.values, 
            names=category_counts.index,
            title="Verdeling van Categorieën",
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(showlegend=True, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Frequency table
        st.markdown("**Frequentietabel:**")
        freq_df = pd.DataFrame({
            'Categorie': category_counts.index,
            'Aantal': category_counts.values,
            'Percentage': (category_counts.values / category_counts.sum() * 100).round(1)
        })
        st.dataframe(freq_df, use_container_width=True, hide_index=True)

def estimate_tokens(text: str) -> int:
    """Rough estimation of tokens (4 characters per token)"""
    return len(text) // 4

def split_responses_into_chunks(responses: List[str], max_chunk_tokens: int = 20000) -> List[List[str]]:
    """Split responses into chunks that fit within token limits"""
    chunks = []
    current_chunk = []
    current_chunk_tokens = 0
    
    for response in responses:
        response_tokens = estimate_tokens(str(response))
        
        # If adding this response would exceed the limit, start a new chunk
        if current_chunk_tokens + response_tokens > max_chunk_tokens and current_chunk:
            chunks.append(current_chunk.copy())
            current_chunk = [response]
            current_chunk_tokens = response_tokens
        else:
            current_chunk.append(response)
            current_chunk_tokens += response_tokens
    
    # Add the last chunk if it has any responses
    if current_chunk:
        chunks.append(current_chunk)
    
    return chunks

def analyze_chunk(client: OpenAI, category: str, chunk_responses: List[str], 
                 custom_instructions: str, max_tokens: int, chunk_num: int, total_chunks: int) -> str:
    """Analyze a single chunk of responses"""
    combined_text = "\n".join([str(response) for response in chunk_responses])
    
    if total_chunks > 1:
        chunk_prompt = f"""
Analyseer de volgende {len(chunk_responses)} responses voor categorie "{category}" (deel {chunk_num} van {total_chunks}).

Geef je antwoord in deze MARKDOWN structuur:

# 📊 Deel-analyse {chunk_num}/{total_chunks}: {category}

## 📝 Korte Samenvatting van Dit Deel
[Beschrijf in 2-3 heldere zinnen wat deze subset van responses bevat]

## 🔍 Hoofdpunten in Dit Deel

### 1. [Belangrijk Thema in Dit Deel]
[Concrete toelichting gebaseerd op responses]

### 2. [Tweede Thema in Dit Deel]  
[Concrete toelichting gebaseerd op responses]

## ⚡ Belangrijke Bevindingen in Dit Deel
- **[Bevinding 1]**: [Details uit deze responses]
- **[Bevinding 2]**: [Details uit deze responses]
- **⚠️ Onzekerheden**: [Als iets onduidelijk is in deze subset]

INSTRUCTIES: Blijf dicht bij originele tekst, geen interpretaties.

RESPONSES DEEL {chunk_num}:
{combined_text}
"""
    else:
        chunk_prompt = f"""
Analyseer de volgende {len(chunk_responses)} responses voor categorie "{category}".

Geef je antwoord in deze MARKDOWN structuur:

# 📊 Analyse: {category}

## 📝 Korte Samenvatting
[Beschrijf in 3-5 heldere zinnen wat deze responses in grote lijnen bevatten]

## 🔍 Hoofdpunten

### 1. [Belangrijk Thema]
[Concrete toelichting gebaseerd op responses]

### 2. [Tweede Thema]  
[Concrete toelichting gebaseerd op responses]

### 3. [Derde Thema]
[Concrete toelichting gebaseerd op responses]

## ⚡ Belangrijke Bevindingen
- **[Bevinding 1]**: [Details uit de responses]
- **[Bevinding 2]**: [Details uit de responses]
- **⚠️ Onzekerheden**: [Als iets onduidelijk is in de data]

INSTRUCTIES: Blijf dicht bij originele tekst, geen interpretaties.

RESPONSES:
{combined_text}
"""
    
    if custom_instructions.strip():
        prompt = f"{chunk_prompt}\n\nExtra instructies:\n{custom_instructions}"
    else:
        prompt = chunk_prompt
    
    # API call
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "Je bent een expert analist die heldere, gestructureerde Markdown samenvattingen maakt. Gebruik precies de gevraagde structuur."},
            {"role": "user", "content": prompt}
        ],
        max_completion_tokens=max_tokens
    )
    
    return response.choices[0].message.content

def combine_chunk_analyses(client: OpenAI, category: str, chunk_analyses: List[str], 
                          custom_instructions: str, max_tokens: int, total_responses: int) -> str:
    """Combine multiple chunk analyses into one final summary"""
    combined_analyses = "\n\n---\n\n".join(chunk_analyses)
    
    combine_prompt = f"""
Hieronder staan {len(chunk_analyses)} deel-analyses voor categorie "{category}" met in totaal {total_responses} responses.

Combineer deze deel-analyses tot één complete, gestructureerde samenvatting:

# 📊 Volledige Analyse: {category}

## 📝 Korte Samenvatting
[Beschrijf in 3-5 heldere zinnen de belangrijkste bevindingen uit alle analyses]

## 🔍 Hoofdpunten

### 1. [Belangrijk Overkoepelend Thema]
[Gebaseerd op alle deel-analyses]

### 2. [Tweede Overkoepelend Thema]  
[Gebaseerd op alle deel-analyses]

### 3. [Derde Overkoepelend Thema]
[Gebaseerd op alle deel-analyses]

## ⚡ Belangrijke Bevindingen
- **[Bevinding 1]**: [Gecombineerd uit alle analyses]
- **[Bevinding 2]**: [Gecombineerd uit alle analyses]
- **⚠️ Onzekerheden**: [Onzekerheden uit alle analyses]

INSTRUCTIES: Combineer en syntheseer de deel-analyses, verwijder duplicaten, behoud belangrijke details.

DEEL-ANALYSES OM TE COMBINEREN:
{combined_analyses}
"""
    
    if custom_instructions.strip():
        prompt = f"{combine_prompt}\n\nExtra instructies:\n{custom_instructions}"
    else:
        prompt = combine_prompt
    
    # API call to combine
    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "Je bent een expert analist die meerdere analyses kan combineren tot één heldere, gestructureerde samenvatting zonder duplicatie."},
            {"role": "user", "content": prompt}
        ],
        max_completion_tokens=max_tokens
    )
    
    return response.choices[0].message.content

def analyze_categories(df: pd.DataFrame, category_col: str, response_col: str, 
                      selected_categories: List[str], client: OpenAI, custom_instructions: str, 
                      max_tokens: int):
    """Analyze selected categories using GPT-5-nano"""
    
    st.header("😺 Catalyse Analyse Resultaten")
    
    # Show token setting info
    token_info = ""
    if max_tokens == 1000:
        token_info = "Kort (1000 tokens)"
    elif max_tokens == 2000:
        token_info = "Middel (2000 tokens)" 
    elif max_tokens == 3500:
        token_info = "Lang (3500 tokens)"
    else:
        token_info = f"Custom ({max_tokens} tokens)"
    
    st.info(f"🐈‍⬛ Samenvatting lengte: {token_info}")
    
    # Store token info in session state for downloads
    st.session_state['token_info'] = token_info
    
    results = {}
    progress_bar = st.progress(0)
    
    for i, category in enumerate(selected_categories):
        st.subheader(f"🐈 Categorie: {category}")
        
        # Get responses for this category
        category_data = df[df[category_col] == category][response_col].dropna()
        response_count = len(category_data)
        
        if response_count == 0:
            st.warning(f"🙀 Geen responses gevonden voor categorie '{category}'")
            continue
        
        # Get all responses for this category
        combined_responses = category_data.tolist()
        
        # Split responses into chunks that fit within rate limits
        # Use a more conservative limit for input tokens to account for prompt overhead
        max_input_tokens = 25000  # Leave room for rate limits (30k) and output tokens
        chunks = split_responses_into_chunks(combined_responses, max_input_tokens)
        
        total_estimated_tokens = sum(estimate_tokens(str(resp)) for resp in combined_responses)
        
        st.info(f"📊 {len(combined_responses)} responses (~{total_estimated_tokens:,} tokens) → {len(chunks)} chunk{'s' if len(chunks) > 1 else ''}")
        
        if len(chunks) > 1:
            st.warning(f"⚠️ Grote dataset gedetecteerd! Splitsen in {len(chunks)} delen voor API rate limits.")
        
        try:
            chunk_analyses = []
            
            # Process each chunk
            for chunk_idx, chunk_responses in enumerate(chunks, 1):
                chunk_tokens = sum(estimate_tokens(str(resp)) for resp in chunk_responses)
                
                with st.spinner(f"Analyseren deel {chunk_idx}/{len(chunks)} van categorie '{category}' (~{chunk_tokens:,} tokens, {len(chunk_responses)} responses)..."):
                    
                    chunk_analysis = analyze_chunk(
                        client, category, chunk_responses, 
                        custom_instructions, max_tokens, chunk_idx, len(chunks)
                    )
                    
                    if chunk_analysis and chunk_analysis.strip():
                        chunk_analyses.append(chunk_analysis)
                        st.success(f"✅ Deel {chunk_idx}/{len(chunks)} succesvol geanalyseerd")
                        
                        # Show partial result for transparency
                        if len(chunks) > 1:
                            with st.expander(f"👀 Bekijk deel-analyse {chunk_idx}/{len(chunks)}", expanded=False):
                                st.markdown(chunk_analysis)
                    else:
                        st.error(f"😾 Fout bij analyse van deel {chunk_idx}/{len(chunks)}")
                        continue
            
            # Combine chunk analyses if we have multiple chunks
            if len(chunk_analyses) == 0:
                st.error(f"😾 Geen succesvolle analyses voor categorie '{category}'")
                continue
            elif len(chunk_analyses) == 1:
                # Single chunk - use as final summary
                summary = chunk_analyses[0]
                st.success(f"✅ Analyse voltooid voor categorie '{category}'")
            else:
                # Multiple chunks - combine them
                with st.spinner(f"Combineren van {len(chunk_analyses)} deel-analyses voor '{category}'..."):
                    summary = combine_chunk_analyses(
                        client, category, chunk_analyses, 
                        custom_instructions, max_tokens, response_count
                    )
                    
                    if summary and summary.strip():
                        st.success(f"✅ {len(chunk_analyses)} deel-analyses succesvol gecombineerd voor '{category}'")
                    else:
                        st.error(f"😾 Fout bij combineren van analyses voor '{category}'")
                        # Fallback: use the first chunk analysis
                        summary = chunk_analyses[0]
                        st.info("🔄 Fallback: gebruik eerste deel-analyse als samenvatting")
            
            results[category] = {
                'summary': summary,
                'count': response_count
            }
            
            # Display result using rich styled summary
            display_rich_summary(category, summary, response_count, token_info)
            
            # Expander with all responses for this category
            with st.expander(f"😼 Bekijk alle {response_count} responses voor '{category}'"):
                # Create dataframe with responses and index
                responses_df = pd.DataFrame({
                    'Nr.': range(1, len(combined_responses) + 1),
                    'Response': combined_responses
                })
                
                st.dataframe(
                    responses_df, 
                    use_container_width=True,
                    hide_index=True,
                    height=min(400, len(responses_df) * 35 + 40)  # Dynamic height with max 400px
                )
                
                # Show some basic stats
                col_stats1, col_stats2, col_stats3 = st.columns(3)
                with col_stats1:
                    avg_length = round(responses_df['Response'].str.len().mean())
                    st.metric("Gem. Lengte", f"{avg_length} chars")
                with col_stats2:
                    total_chars = responses_df['Response'].str.len().sum()
                    st.metric("Totaal Chars", f"{total_chars:,}")
                with col_stats3:
                    unique_responses = responses_df['Response'].nunique()
                    st.metric("Unieke Responses", f"{unique_responses}/{len(responses_df)}")
            
            st.markdown("---")
        
        except Exception as e:
            st.error(f"😾 Catalyse fout bij het analyseren van categorie '{category}': {str(e)}")
        
        # Update progress
        progress_bar.progress((i + 1) / len(selected_categories))
    
    # Store results in session state so they persist after page reloads
    if results:
        st.session_state['analysis_results'] = results
        st.session_state['has_results'] = True

def show_previous_results():
    """Show previous analysis results if they exist in session state"""
    if 'has_results' in st.session_state and st.session_state['has_results']:
        results = st.session_state.get('analysis_results', {})
        token_info = st.session_state.get('token_info', 'Onbekend')
        
        if results:
            with st.expander("😸 Bekijk Vorige Catalyse Resultaten", expanded=False):
                st.info(f"🐈‍⬛ Samenvatting lengte: {token_info}")
                
                for category, data in results.items():
                    # Use rich styled display for previous results too
                    display_rich_summary(category, data['summary'], data['count'], token_info)

def show_download_section():
    """Show download section using session state results"""
    if 'has_results' in st.session_state and st.session_state['has_results']:
        results = st.session_state.get('analysis_results', {})
        token_info = st.session_state.get('token_info', 'Onbekend')
        
        if results:
            st.markdown("---")
            st.subheader("😻 Catalyse Download Opties")
            
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.markdown(f"**😺 Rapport klaar**: {len(results)} categorieën geanalyseerd met {token_info}")
            with col2:
                # Create DOCX download
                doc_buffer = create_docx_buffer(results, token_info)
                st.download_button(
                    label="🐱 Download Catalyse Rapport",
                    data=doc_buffer,
                    file_name=f"catalyse_analyse_{pd.Timestamp.now().strftime('%Y%m%d_%H%M')}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    type="primary"
                )
            with col3:
                if st.button("🙀 Wis Resultaten", help="Verwijder de huidige analyse resultaten"):
                    st.session_state['has_results'] = False
                    st.session_state['analysis_results'] = {}
                    st.session_state['token_info'] = ''
                    st.rerun()

def create_docx_buffer(results: Dict, token_info: str) -> bytes:
    """Create DOCX buffer with all summaries"""
    
    doc = Document()
    doc.add_heading('🐱 Catalyse - AI Data Analyse Rapport', 0)
    
    doc.add_paragraph(f'😺 Gegenereerd op: {pd.Timestamp.now().strftime("%d-%m-%Y %H:%M")}')
    doc.add_paragraph(f'🐈 Aantal geanalyseerde categorieën: {len(results)}')
    doc.add_paragraph(f'🐈‍⬛ Samenvatting lengte: {token_info}')
    doc.add_paragraph(f'😼 AI Model gebruikt: GPT-5-nano')
    doc.add_paragraph('')
    doc.add_paragraph('😻 Dit rapport is gegenereerd door Catalyse - jouw AI-powered data analyse assistent.')
    
    for category, data in results.items():
        doc.add_heading(f'🐈 Categorie: {category}', level=1)
        doc.add_paragraph(f'📊 Aantal responses: {data["count"]}')
        doc.add_paragraph('')
        doc.add_paragraph(data['summary'])
        doc.add_page_break()
    
    # Save to bytes buffer
    doc_buffer = io.BytesIO()
    doc.save(doc_buffer)
    doc_buffer.seek(0)
    
    return doc_buffer.getvalue()

# Legacy function removed - now using session state approach

if __name__ == "__main__":
    main()

from pathlib import Path 
import pandas as pd 
from scipy.stats import pearsonr
from smolagents import tool 
import os 

api_key = os.getenv("OPENAI_API_KEY")

# --- Task 1: Define Your Tools --- # 
df = None 
data_dir = Path("resources/happiness_project")
print(data_dir.exists())
print(list(data_dir.glob("*.csv")))

#---Tool 1 ---
@tool
def load_happiness_data() -> dict:
    """
    Load the World Happiness dataset into the global dataframe 'df'. 

    The dataset is stored in memory in the global variable 'df'. 

    Returns:
        dict: Dataset information containing shape and columns. 
    
    Note:
        This tool returns metadata only, not the DataFrame itself.
    """

    global df

    data_dir = Path("resources/happiness_project")

    COLUMN_NAMES = {
        "Country": "country",
        "Regional indicator": "region",
        "Happiness score": "happiness_score",
        "Ladder score": "happiness_score",   # the 2024 file uses this name
        "GDP per capita": "gdp_per_capita",
    }


    frames = []
    for path in sorted(data_dir.glob("world_happiness_*.csv")):
        year_df = pd.read_csv(path, sep=";", decimal=",")
        year_df = year_df.rename(columns=COLUMN_NAMES)
        year_df["year"] = int(path.stem.split("_")[-1])   # "world_happiness_2020" -> 2020
        frames.append(year_df)

    if not frames: 
        return { "error": f"No CSV files found in {data_dir}"}

    df = pd.concat(frames, ignore_index=True)

    return {
        "shape": df.shape,
        "columns": df.columns.tolist()
    }


#---Tool 2 ---
@tool
def summarize_column(column: str) -> dict:
    """Return descriptive statistics for a single column.
    
    Args:
        column: Name of the column to summarize.
    
    Returns:
        A dictionary containing summary statistics.
    """
    global df 

    if df is None:
        return {"error": "No data loaded."}

    if column not in df.columns: 
        return {"error": f"Column '{column}' not found."}
    
    return df[column].describe().to_dict()


#---Tool 3 --- 
@tool
def compute_correlation(col1: str, col2: str) -> dict:
    """
    Compute the Pearson correlation coefficient and p-value between two numeric columns.

    Args:
        col1 (str): First numeric column.
        col2 (str): Second numeric column. 
    
    Returns:
        dict: Correlation results including pearson_r and p_value.

    """
    global df 

    if df is None:
        return {"error": "No data loaded."}

    if col1 not in df.columns: 
        return {"error": f"Column '{col1}' not found."}

    if col2 not in df.columns: 
        return {"error": f"Column '{col2}' not found."}

    try:
        valid = df[[col1, col2]].dropna()

        r, p = pearsonr(valid[col1], valid[col2])

        return {
            "col1": col1,
            "col2": col2,
            "pearson_r": round(r, 4),
            "p_value": round(p, 4)
        }
    except Exception as e: 
        return {"error": str(e)}

    
#---Tool 4 --- 
@tool 
def get_top_n_countries(
    column: str,
    year: int,
    n: int = 5
) -> dict:
    """
    Return the top N countries for a metric in a given year.
    
    Args:
        column (str): Column used for ranking.
        year (int): Year to filter by.
        n (int): Number of countries to return.

    Returns: 
        dict: Ranked country results or error message.

    """
    global df 

    if df is None:
        return {"error": "No data loaded."}

    if column not in df.columns: 
        return {"error": f"Column '{column}' not found."}

    try:
        year_df = df[df["year"] == year]

        if year_df.empty: 
            return {"error": f"No data for year {year}."}

        top = (year_df.sort_values(by=column, ascending=False)
               [["country", column]].head(n))

        return {
            "year": year,
            "column": column,
            "results": top.to_dict(orient="records")
        }
    
    except Exception as e: 
        return {"error": str(e)}


# --- Task 2: Build the Agent --- # 
from smolagents import CodeAgent, OpenAIServerModel

model = OpenAIServerModel(api_key=api_key, model_id="gpt-4o-mini")

SYSTEM_PROMPT = """
You are a data analyst assistant for the World Happiness dataset.

The tool load_happiness-data loads the dataset into a global dataframe named df. 
It returns metadata only (shape and columns), not the dataframe itself. 

Use the available tools for loading data, summarizing columns, computing correlations,
and ranking countries. Write Python code directly only when the tools are not sufficient
(for example, when creating custom plots or computing something the tools don't cover).
Be concise and student-friendly in your responses.
"""

agent = CodeAgent(
    tools=[
        load_happiness_data, 
        summarize_column, 
        compute_correlation, 
        get_top_n_countries
    ],
    model=model,
    instructions=SYSTEM_PROMPT,
    additional_authorized_imports=[
        "pandas", 
        "matplotlib.pyplot", 
        "scipy.stats"
    ],
    max_steps=8,
)

if __name__ == "__main__":


# --- Task 3: Run Guided Queries --- # 

    queries = [
        "Load the happiness data and tell me its shape and column names.",
        "Summarize the happiness_score column.",
        "What is the correlation between gdp_per_capita and happiness_score? Is it statistically significant?",
        "Show me the top 5 happiest countries in 2020.",
        "Plot happiness_score over the years as a line chart, with one line per region. Save the plot to outputs/happiness_by_region.png.",
    ]

    for query in queries:
        print(f"\n--- Query: {query} ---")
        response = agent.run(query, reset=False)
        print(response)


# --- Task 4: Your Own Questions --- # 
    # My query 1
    my_query_1 = "Show me the top 8 happiest countries in 2022." 

    response_1 = agent.run(my_query_1, reset=False)
    print(response_1)
# Comment: Did this trigger tool use, code generation, or both?
#   It should trigger tool use first since the agent should be able to solve this using get_top_n-countries without writing code. 

    # My query 2
    my_query_2 = "Create a histogram of happiness_score and save it as outputs/happiness_histogram.png."  

    response_2 = agent.run(my_query_2, reset=False)
    print(response_2)
# Comment: Did this trigger tool use, code generation, or both?
#   It should trigger both. The agent needs to load the dataset but none of the tools create plots so it should write matplotlib code in order to create the histogram. 


# --- Task 5: reflection --- # 
#     --- Reflection ---
#
# 1. In Query 3, how did the agent report the correlation? The `compute_correlation` tool
#    returns both a Pearson r and a p-value — did the agent compute and communicate the
#    result sensibly (for example, describing the strength and direction of the
#    relationship, and noting how confident we can be in it)?
#       - The agent correctly used the tool and gave both the Pearson correlation coefficient (r=0.6313) and the p-value (p=0.0). But the model didn't explain the result 
#       it just gave the raw output. the p-value 0.0 does indicate the relationship is statistically significant so the observed correlation is not due to random chance. 

# 2. Did any of the agent's responses surprise you — either by being more capable than
#    you expected, or less? Describe one specific example.
#       - I was suprised with the plotting query because it was able to generate the appropriate matplotlib code to create a visualization. Although, it was not able to access the global dataframe
#         which did cause the plot creation to fail. 

# 3. What one additional tool would make this agent meaningfully more useful?
#    Describe what it would do and what kind of question it would help the agent answer.
#    (You do not need to implement it.)
#       - I would implement a tool that would help return a loaded dataset directly to the agent enviroment. So that the agent will be able to perform custom analyses without having to rely on global df variable access. 
#         doing this would help answer questions that require filtering or plotting data. 
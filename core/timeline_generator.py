# core/timeline_generator.py

def generate_timeline(dataframe):

    if dataframe is None:

        return None

    sorted_dataframe = dataframe.sort_values(
        by="visit_time",
        ascending=False
    )

    return sorted_dataframe
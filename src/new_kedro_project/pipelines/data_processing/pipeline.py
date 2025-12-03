from kedro.pipeline import Node, Pipeline

from .nodes import create_model_input_table, preprocess_companies, preprocess_shuttles
from new_kedro_project import settings
from kedro.config import OmegaConfigLoader


def create_pipeline(**kwargs) -> Pipeline:
    conf_path = str(settings.CONF_SOURCE)
    conf_loader = OmegaConfigLoader(conf_source=conf_path)
    params = conf_loader["parameters"]
    queries_folder = params["data_ingestion"]["queries"]["queries_folder"]
    print(queries_folder)  # Doesn't work right now, don't really expect it to
    return Pipeline(
        [
            Node(
                func=preprocess_companies,
                inputs="companies",
                outputs="preprocessed_companies",
                name="preprocess_companies_node",
            ),
            Node(
                func=preprocess_shuttles,
                inputs="shuttles",
                outputs="preprocessed_shuttles",
                name="preprocess_shuttles_node",
            ),
            Node(
                func=create_model_input_table,
                inputs=["preprocessed_shuttles", "preprocessed_companies", "reviews"],
                outputs="model_input_table",
                name="create_model_input_table_node",
            ),
        ]
    )



import os
from src.predict import run_pipeline

if __name__ == "__main__":
    
    output_path = "outputs/predictions.csv"

    #  Create outputs folder automatically
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    run_pipeline(
        test_path="data/arvyax_test_inputs_120.csv",
        output_path=output_path
    )
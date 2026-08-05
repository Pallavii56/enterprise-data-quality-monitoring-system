"""
=========================================================
Enterprise Data Quality Monitoring System
Module : load_data.py

Purpose:
Loads the dataset safely and returns
a Pandas DataFrame.
=========================================================
"""

import os
import pandas as pd


def load_dataset(file_path):
    """
    Load dataset from the project folder.

    Parameters
    ----------
    file_path : str
        Relative path from the project root.
        Example:
            data/online_retail.csv

    Returns
    -------
    pandas.DataFrame
        Loaded dataset

    None
        If loading fails.
    """

    try:

        # =====================================================
        # Project Root
        # =====================================================

        current_directory = os.path.dirname(
            os.path.abspath(__file__)
        )

        project_root = os.path.dirname(current_directory)

        # =====================================================
        # Dataset Path
        # =====================================================

        absolute_path = os.path.join(
            project_root,
            file_path
        )

        absolute_path = os.path.normpath(absolute_path)

        # =====================================================
        # Display Information
        # =====================================================

        print("\nCurrent Working Directory:")
        print(project_root)

        print("\nReading Dataset From:")
        print(absolute_path)

        # =====================================================
        # Check File Exists
        # =====================================================

        if not os.path.exists(absolute_path):
            print("\nDataset not found.")
            return None

        # =====================================================
        # Read CSV
        # =====================================================

        df = pd.read_csv(
            absolute_path,
            encoding="ISO-8859-1"
        )

        print("\n" + "=" * 60)
        print("DATASET LOADED SUCCESSFULLY")
        print("=" * 60)

        return df

    except FileNotFoundError:

        print("\nDataset not found.")

    except pd.errors.EmptyDataError:

        print("\nDataset is empty.")

    except Exception as e:

        print("\nUnexpected Error:")
        print(repr(e))

    return None


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    df = load_dataset("data/online_retail.csv")

    if df is not None:
        print("\nDataset Shape:", df.shape)
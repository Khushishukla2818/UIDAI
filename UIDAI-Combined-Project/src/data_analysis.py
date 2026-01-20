import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import os

class UIDAIAnalyzer:
    """
    A class to perform analysis and visualization on UIDAI datasets.
    Refactored from legacy script.py for modularity and extensibility.
    """
    
    def __init__(self, csv_path):
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"Dataset not found at: {csv_path}")
        self.df = pd.read_csv(csv_path, dtype=object)
        self.output_dir = "screenshots" # Default output for charts

    def get_summary(self):
        """Returns basic stats about the dataset."""
        return {
            "Total Records": len(self.df),
            "Columns": list(self.df.columns),
            "States": self.df['State'].nunique(),
            "Total Aadhaar Generated": pd.to_numeric(self.df['AadhaarGenerated'], errors='coerce').sum()
        }

    def plot_distribution(self, column, top_n=10, save=True):
        """Generic method to plot pie charts for any column."""
        counts = self.df[column].value_counts()
        top_counts = counts.head(top_n)
        
        if len(counts) > top_n:
            others_sum = counts[top_n:].sum()
            top_counts['Others'] = others_sum

        plt.figure(figsize=(10, 7))
        plt.pie(top_counts, labels=top_counts.index, autopct='%1.1f%%', startangle=140)
        plt.title(f'Distribution by {column}')
        plt.axis('equal')
        
        if save:
            if not os.path.exists(self.output_dir):
                os.makedirs(self.output_dir)
            file_path = os.path.join(self.output_dir, f"{column.lower()}_distribution.png")
            plt.savefig(file_path)
            plt.close()
            return file_path
        else:
            plt.show()

    def run_all_analysis(self):
        """Runs a standard suite of analyses."""
        columns_to_plot = ['Registrar', 'EnrolmentAgency', 'State', 'Gender']
        saved_files = []
        for col in columns_to_plot:
            if col in self.df.columns:
                saved_files.append(self.plot_distribution(col))
        return saved_files

if __name__ == "__main__":
    # Example usage (requires UIDAI.csv in data folder)
    try:
        analyzer = UIDAIAnalyzer("data/UIDAI_sample.csv")
        print(f"Dataset loaded. Summary: {analyzer.get_summary()}")
        analyzer.run_all_analysis()
        print("Analysis complete. Charts saved to screenshots/ folder.")
    except Exception as e:
        print(f"Error during analysis: {e}")

```markdown
# Legal Eagle: Unsupervised Document Clustering for Contract Analysis

## Overview

Legal Eagle is a project focused on applying unsupervised document clustering techniques to a large corpus of legal contracts. The goal is to automatically group similar contracts together, enabling the identification of common clauses, agreement types, and potential anomalies, all without requiring pre-defined labels or extensive manual review. This provides a valuable tool for legal professionals to quickly understand and navigate large document sets, facilitating efficient contract analysis and risk assessment.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone [repository_url]
    cd [repository_directory]
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the main script:**
    ```bash
    python main.py
    ```

   *Note: You may need to adjust the `main.py` script to point to your specific contract data. Refer to the comments within the script for instructions.*

## Example Output

After running the script, you can expect the following output:

*   **Cluster Assignments:** The script will output a list or table indicating which cluster each contract has been assigned to. This can be saved to a file (e.g., CSV) for further analysis.

*   **Cluster Summaries (Optional):** Depending on the configuration, the script may also generate summaries for each cluster, highlighting the most frequent terms or phrases within that cluster. This provides insights into the common themes and content of each group.

*   **Visualization (Optional):** The script might include visualizations (e.g., scatter plots using dimensionality reduction techniques like PCA or t-SNE) to illustrate the relationships between clusters.

The exact output format and content will depend on the specific configuration and clustering algorithm used.
```
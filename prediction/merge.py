import nbformat

# Load all notebooks
notebooks = [
    "eda_AryaKD_rev1.ipynb",
    "Notebook_AryaKD_final.ipynb",
   
]

# Read and merge the notebooks
merged_notebook = nbformat.v4.new_notebook()
for notebook in notebooks:
    with open(notebook, 'r', encoding='utf-8') as f:
        nb = nbformat.read(f, as_version=4)
        merged_notebook.cells.extend(nb.cells)

# Save the merged notebook
with open("TERAKHIR_Notebook_AryaKD_final.ipynb", 'w', encoding='utf-8') as f:
    nbformat.write(merged_notebook, f)

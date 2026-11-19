import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showerror
import TestConnect as tc


def make_result_tab(parent, result):
    frame = ttk.Frame(parent)

    if "message" in result:
        ttk.Label(frame, text=result["message"], padding=10).pack(anchor="nw")
        return frame

    columns = result["columns"]
    tree = ttk.Treeview(frame, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="w")

    for row in result["rows"]:
        tree.insert("", tk.END, values=["NULL" if v is None else str(v) for v in row])

    ysb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    xsb = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=ysb.set, xscrollcommand=xsb.set)

    tree.grid(row=0, column=0, sticky="nsew")
    ysb.grid(row=0, column=1, sticky="ns")
    xsb.grid(row=1, column=0, sticky="ew")
    frame.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)
    return frame


def sql_send():
    query = input_text.get("1.0", "end-1c").strip()
    if not query:
        return

    try:
        results = tc.execute_query(query)
    except tc.SQLQueryError as e:
        status_var.set("Query failed")
        showerror("SQL Error", str(e))
        return
    except Exception as e:  # e.g. can't connect to the server at all
        status_var.set("Could not run query")
        showerror("Error", str(e))
        return


    for tab in notebook.tabs():
        notebook.forget(tab)
    for i, result in enumerate(results, start=1):
        notebook.add(make_result_tab(notebook, result), text=f"Result {i}")


    first = results[0]
    if "rows" in first:
        text = f"{len(first['rows'])} row(s) returned"
        if first["truncated"]:
            text += " (display limit reached)"
    else:
        text = first["message"]
    if len(results) > 1:
        text += f" | {len(results)} result sets"
    status_var.set(text)


root = tk.Tk()
root.title('WAMUSEMENT PARK LAND')
root.geometry("900x600")

input_frame = ttk.Frame(root)
input_frame.pack(fill=tk.BOTH, padx=10, pady=(10, 0))
input_text = tk.Text(input_frame, height=8)
input_scroll = ttk.Scrollbar(input_frame, command=input_text.yview)
input_text.configure(yscrollcommand=input_scroll.set)
input_scroll.pack(side=tk.RIGHT, fill=tk.Y)
input_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

button = ttk.Button(root, text="Execute", command=sql_send)
button.pack(pady=10)
root.bind("<Control-Return>", lambda event: sql_send())

notebook = ttk.Notebook(root)
notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 5))

status_var = tk.StringVar(value="Ready")
ttk.Label(root, textvariable=status_var, anchor="w").pack(fill=tk.X, padx=10, pady=(0, 8))

root.mainloop()